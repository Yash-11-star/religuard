## Reliability problems found after your last change

### P11: Checkout answers within 3 s with a 5xx error while it is dead; after restart checkouts succeed within 10 s and no order stays PENDING

- **Fault injected:** The Payment or Inventory process is killed (SIGKILL) and later restarted
- **Expected:** Checkout answers within 3 s with a 5xx error while it is dead; after restart checkouts succeed within 10 s and no order stays PENDING
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 0.333 s
  - assertion: AssertionError: expected an error while payment is dead, got 202
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order a0de9b29…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   1.505  payment    POST /charge     charged       attempt=1
   1.509  inventory  POST /commit     COMMITTED     
   1.512  order      final status     CONFIRMED     
```

### P1: Checkout answers within 3 s with an error, instead of hanging on Payment

- **Fault injected:** Payment responds 5 s late on every call (network latency) (active at the end of the check: payment: latency {'latency': 5000, 'jitter': 0})
- **Expected:** Checkout answers within 3 s with an error, instead of hanging on Payment
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 2.107 s
  - assertion: AssertionError: expected an error, got 202: {"order_id":"52672f09a3bc4d4884e519f8af63201a","status":"PENDING","charge_id":null}
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order 52672f09…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   0.005  payment    POST /charge     charged       attempt=1
   1.098  payment    POST /charge     replayed      attempt=2, gap_since_previous_s=1.092
   2.095  order      final status     PENDING       
```

### P3: Checkout answers within 3 s with a clean 503 and a JSON error code

- **Fault injected:** Payment is down (connection refused) (active at the end of the check: payment proxy disabled)
- **Expected:** Checkout answers within 3 s with a clean 503 and a JSON error code
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 0.387 s
  - assertion: AssertionError: got 202: {"order_id":"00b51215d30e4fb68798b723946b6187","status":"PENDING","charge_id":null}
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order 00b51215…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   0.379  order      final status     PENDING       
```

### P4: Payment receives at most 3 attempts for one checkout (bounded retries)

- **Fault injected:** Payment returns HTTP 503 for the next 10 calls
- **Expected:** Payment receives at most 3 attempts for one checkout (bounded retries)
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 0.446 s
  - Payment received 11 /charge attempt(s) for that checkout
  - assertion: AssertionError: Payment received 11 attempts (checkout returned 202)
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order db4257b0…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   0.006  payment    POST /charge     fault_503     attempt=1
   0.097  payment    POST /charge     fault_503     attempt=2, gap_since_previous_s=0.091
   0.412  payment    POST /charge     fault_503     attempt=3, gap_since_previous_s=0.315
   0.765  payment    POST /charge     fault_503     attempt=4, gap_since_previous_s=0.352
   1.289  payment    POST /charge     fault_503     attempt=5, gap_since_previous_s=0.524
   2.578  payment    POST /charge     fault_503     attempt=6, gap_since_previous_s=1.289
   4.905  payment    POST /charge     fault_503     attempt=7, gap_since_previous_s=2.327
   8.252  payment    POST /charge     fault_503     attempt=8, gap_since_previous_s=3.347
  13.928  payment    POST /charge     fault_503     attempt=9, gap_since_previous_s=5.676
  18.032  payment    POST /charge     fault_503     attempt=10, gap_since_previous_s=4.105
  21.642  payment    POST /charge     charged       attempt=11, gap_since_previous_s=3.61
  21.654  inventory  POST /commit     COMMITTED     
  21.659  order      final status     CONFIRMED     
```

### P8: The stock reserved for the failed checkout is released (available/reserved unchanged)

- **Fault injected:** Payment declines the card, or is down for the whole checkout (active at the end of the check: payment proxy disabled)
- **Expected:** The stock reserved for the failed checkout is released (available/reserved unchanged)
- **Observed:**
  - stock of SKU-1: 100 available, 0 reserved
  - checkout answered HTTP 202 `PENDING` after 0.341 s
  - assertion: AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"55d1ee3590514c6f82c823c1e8b03cee","status":"PENDING","charge_id":null}
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order 55d1ee35…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=3
   0.333  order      final status     PENDING       
```

### The part of your last change most related to these failures

Files: services/order/app.py

```diff
--- services/order/app.py
@@ -230,6 +254,76 @@ def start_finalizer(order_id: str, status: str, error: str | None, release: bool
     return task
 
 
+# ---------------------------------------------------------------- payment retries
+
+
+async def defer_payment(order_id: str, error: str) -> bool:
+    """Hand a PENDING order to the payment retrier. False if that could not be saved."""
+    try:
+        saved = await db(
+            "fetchval",
+            """UPDATE orders SET error = $2, updated_at = now(),
+                      payment_retry_until = now() + make_interval(secs => $3),
+                      payment_next_at = now() + make_interval(secs => $4)
+               WHERE id = $1 AND status = 'PENDING' RETURNING id""",
+            order_id, error, PAYMENT_RETRY_WINDOW, PAYMENT_RETRY_INTERVAL,
+            timeout=DEFER_TIMEOUT,
+        )
+    except CheckoutFailed:
+        return False
+    return saved is not None
+
+
+async def retry_payment(row) -> None:
+    """One background charge attempt. Confirms, fails, or schedules the next attempt.
+
+    The window is checked after the attempt, so an order found expired (e.g. after a restart)
+    still gets one chance to learn that it was already charged.
+    """
+    order_id = row["id"]
+    try:
+        paid = await charge(order_id, row["amount"], Deadline(ATTEMPT_TIMEOUT), attempts=1)
+    except PaymentTemporarilyFailed as exc:
+        delay = min(BACKOFF_BASE * 2 ** min(row["payment_attempts"] + 2, 10), PAYMENT_RETRY_MAX_DELAY)
+        delay *= random.uniform(0.5, 1.5)
+        try:
+            expired = await db(
+                "fetchval",
+                """UPDATE orders SET error = $2, payment_attempts = payment_attempts + 1,
+                          payment_next_at = now() + make_interval(secs => $3)
+                   WHERE id = $1 AND status = 'PENDING' RETURNING now() >= payment_retry_until""",
+                order_id, exc.code, delay,
+            )
+        except CheckoutFailed:
+            return  # picked up again on a later pass
+        if expired:
+            start_finalizer(order_id, "FAILED", exc.code, release=True)
+    except CheckoutFailed as exc:
+        start_finalizer(order_id, "FAILED", exc.code, release=True)
+    else:
+        start_finalizer(order_id, "CONFIRMED", None, release=False, charge_id=paid["charge_id"])
+
+
+async def payment_retrier() -> None:
+    while True:
+        await asyncio.sleep(PAYMENT_RETRY_INTERVAL)
+        try:
+            rows = await db(
+                "fetch",
+                """SELECT id, amount, payment_attempts FROM orders
+                   WHERE status = 'PENDING' AND payment_retry_until IS NOT NULL AND payment_next_at <= now()
+                         AND NOT (id = ANY($1::text[]))
+                   ORDER BY payment_next_at LIMIT $2""",
+                list(finalizers), PAYMENT_RETRY_BATCH,
+            )
+        except CheckoutFailed:
+            continue
+        # return_exceptions: one bad response must not stop retries for every other order.
+        await asyncio.gather(
+            *(retry_payment(row) for row in rows if row["id"] not in finalizers), return_exceptions=True
+        )
+
+
 async def reaper() -> None:
     """Fail PENDING orders that no request or finalizer is working on (e.g. an insert that landed late)."""
     while True:
@@ -181,15 +198,22 @@ async def reserve(order_id: str, req: CheckoutRequest, deadline: Deadline) -> No
     raise CheckoutFailed(code if code in ("out_of_stock", "unknown_sku") else "inventory_unavailable")
 
 
-async def charge(order_id: str, amount: Decimal, deadline: Deadline) -> dict:
-    resp = await call(
-        "payment", f"{PAYMENT_URL}/charge", deadline,
-        json={"order_id": order_id, "amount": str(amount)},
-        headers={"Idempotency-Key": f"order-{order_id}"},  # same key on every retry
-    )
+async def charge(order_id: str, amount: Decimal, deadline: Deadline, attempts: int = MAX_ATTEMPTS) -> dict:
+    try:
+        resp = await call(
+            "payment", f"{PAYMENT_URL}/charge", deadline, attempts,
+            json={"order_id": order_id, "amount": str(amount)},
+            headers={"Idempotency-Key": f"order-{order_id}"},  # same key on every retry
+        )
+    except CheckoutFailed as exc:
+        raise PaymentTemporarilyFailed(exc.code) from exc
     if resp.status_code == 200:
         return resp.json()
-    raise CheckoutFailed("card_declined" if resp.status_code == 402 else "payment_unavailable")
+    if resp.status_code == 402:
+        raise CheckoutFailed("card_declined")
+    # A 500 is worth retrying too: the Idempotency-Key makes a repeat safe.
+    failed = PaymentTemporarilyFailed if resp.status_code >= 500 else CheckoutFailed
+    raise failed("payment_unavailable")
 
 
 # ---------------------------------------------------------------- finishing orders
@@ -40,6 +43,11 @@ BACKOFF_BASE = 0.1          # seconds; before retry n we wait BACKOFF_BASE * 2**
 CHECKOUT_DEADLINE = 2.5     # seconds; every checkout answers within this
 DB_TIMEOUT = 1.0            # seconds per DB statement (including getting a connection)
 STALE_PENDING_AFTER = 3.0   # seconds; the reaper fails older PENDING orders that nobody is finishing
+PAYMENT_RETRY_WINDOW = 60.0 # seconds a PENDING order keeps retrying payment before it fails
+PAYMENT_RETRY_MAX_DELAY = 5.0  # seconds; cap on the backoff between background payment attempts
+PAYMENT_RETRY_INTERVAL = 0.25  # seconds between payment retrier passes
+PAYMENT_RETRY_BATCH = 20    # background charges in flight at once, so recovery is not a stampede
+DEFER_TIMEOUT = 0.4         # seconds of the checkout deadline kept for saving the retry state
 NOTIFY_INTERVAL = 0.5       # seconds between notifier passes
 NOTIFY_BATCH = 20           # notifications sent concurrently per pass
 RETRYABLE_STATUS = {502, 503, 504}
@@ -408,7 +505,11 @@ async def checkout(req: CheckoutRequest, idempotency_key: str | None = Header(de
         return await finish(order_id, "FAILED", "internal_error", deadline, release=True)
 
     try:
-        paid = await charge(order_id, req.amount, deadline)
+        paid = await charge(order_id, req.amount, Deadline(deadline.remaining() - DEFER_TIMEOUT))
+    except PaymentTemporarilyFailed as exc:
+        if await defer_payment(order_id, exc.code):
+            return JSONResponse({"order_id": order_id, "status": "PENDING", "charge_id": None}, status_code=202)
+        return await finish(order_id, "FAILED", exc.code, deadline, release=True)
     except CheckoutFailed as exc:
         return await finish(order_id, "FAILED", exc.code, deadline, release=True)
     except Exception:
@@ -134,14 +150,15 @@ async def db(method: str, query: str, *args, timeout: float = DB_TIMEOUT):
         raise CheckoutFailed("database_unavailable") from exc
 
 
-async def call(dependency: str, url: str, deadline: Deadline, **kwargs) -> httpx.Response:
+async def call(dependency: str, url: str, deadline: Deadline, attempts: int = MAX_ATTEMPTS,
+               **kwargs) -> httpx.Response:
     """POST to a dependency service with a per-attempt timeout, bounded retries, and backoff.
 
     Returns the first non-retryable response. Raises CheckoutFailed("<dependency>_timeout" or
     "<dependency>_unavailable") when attempts or the deadline run out.
     """
     timed_out = False
-    for attempt in range(MAX_ATTEMPTS):
+    for attempt in range(attempts):
         budget = min(ATTEMPT_TIMEOUT, deadline.remaining())
         if budget <= 0:
             break
@@ -155,7 +172,7 @@ async def call(dependency: str, url: str, deadline: Deadline, **kwargs) -> httpx
             timed_out = True
         except httpx.TransportError:
             timed_out = False
-        if attempt + 1 < MAX_ATTEMPTS:
+        if attempt + 1 < attempts:
             delay = BACKOFF_BASE * 2**attempt * random.uniform(0.5, 1.5)
             if delay >= deadline.remaining():
                 break
```
