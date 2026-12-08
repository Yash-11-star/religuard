## Reliability problems found after your last change

### P11: Checkout answers within 3 s with a 5xx error while it is dead; after restart checkouts succeed within 10 s and no order stays PENDING

- **Fault injected:** The Payment or Inventory process is killed (SIGKILL) and later restarted
- **Expected:** Checkout answers within 3 s with a 5xx error while it is dead; after restart checkouts succeed within 10 s and no order stays PENDING
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 2.51 s
  - assertion: AssertionError: expected an error while payment is dead, got 202
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order 7eb1b8dc…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   3.686  payment    POST /charge     charged       attempt=1
   3.692  inventory  POST /commit     COMMITTED     
   3.698  order      final status     CONFIRMED     
```

### P1: Checkout answers within 3 s with an error, instead of hanging on Payment

- **Fault injected:** Payment responds 5 s late on every call (network latency) (active at the end of the check: payment: latency {'latency': 5000, 'jitter': 0})
- **Expected:** Checkout answers within 3 s with an error, instead of hanging on Payment
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 2.526 s
  - assertion: AssertionError: expected an error, got 202: {"order_id":"3d93711cc97542c6b21d4ef3c0491a94","status":"PENDING","charge_id":null}
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order 3d93711c…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   0.003  order      final status     PENDING       
   0.005  payment    POST /charge     charged       attempt=1
   1.096  payment    POST /charge     replayed      attempt=2, gap_since_previous_s=1.091
   2.418  payment    POST /charge     replayed      attempt=3, gap_since_previous_s=1.321
```

### P3: Checkout answers within 3 s with a clean 503 and a JSON error code

- **Fault injected:** Payment is down (connection refused) (active at the end of the check: payment proxy disabled)
- **Expected:** Checkout answers within 3 s with a clean 503 and a JSON error code
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 2.506 s
  - assertion: AssertionError: got 202: {"order_id":"b03f0651223b4ceb940d191c2add615d","status":"PENDING","charge_id":null}
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order b03f0651…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   0.003  order      final status     PENDING       
```

### P4: Payment receives at most 3 attempts for one checkout (bounded retries)

- **Fault injected:** Payment returns HTTP 503 for the next 10 calls
- **Expected:** Payment receives at most 3 attempts for one checkout (bounded retries)
- **Observed:**
  - checkout answered HTTP 202 `PENDING` after 2.506 s
  - Payment received 11 /charge attempt(s) for that checkout
  - assertion: AssertionError: Payment received 11 attempts (checkout returned 202)
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order e8288adc…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=1
   0.008  payment    POST /charge     fault_503     attempt=1
   0.065  payment    POST /charge     fault_503     attempt=2, gap_since_previous_s=0.057
   0.330  payment    POST /charge     fault_503     attempt=3, gap_since_previous_s=0.265
   0.650  payment    POST /charge     fault_503     attempt=4, gap_since_previous_s=0.32
   1.391  payment    POST /charge     fault_503     attempt=5, gap_since_previous_s=0.742
   2.489  payment    POST /charge     fault_503     attempt=6, gap_since_previous_s=1.098
   4.317  payment    POST /charge     fault_503     attempt=7, gap_since_previous_s=1.828
   5.920  payment    POST /charge     fault_503     attempt=8, gap_since_previous_s=1.604
   8.050  payment    POST /charge     fault_503     attempt=9, gap_since_previous_s=2.129
   9.831  payment    POST /charge     fault_503     attempt=10, gap_since_previous_s=1.781
  11.970  payment    POST /charge     charged       attempt=11, gap_since_previous_s=2.139
  11.994  inventory  POST /commit     COMMITTED     
  12.007  order      final status     CONFIRMED     
```

### P8: The stock reserved for the failed checkout is released (available/reserved unchanged)

- **Fault injected:** Payment declines the card, or is down for the whole checkout (active at the end of the check: payment proxy disabled)
- **Expected:** The stock reserved for the failed checkout is released (available/reserved unchanged)
- **Observed:**
  - stock of SKU-1: 100 available, 0 reserved
  - checkout answered HTTP 202 `PENDING` after 2.506 s
  - assertion: AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"80e5ed63002a47da83f5462bb05260d6","status":"PENDING","charge_id":null}
- **Reproduced:** yes, failed again on a second run

Request trace (what the dependencies saw for that checkout):

```
order 80e5ed63…
   t (s)  service    call             status        detail
   0.000  inventory  POST /reserve    RESERVED      sku=SKU-1, qty=3
   0.002  order      final status     PENDING       
```

### The part of your last change most related to these failures

Files: services/order/app.py

```diff
--- services/order/app.py
@@ -129,15 +132,17 @@ async def db(method: str, query: str, *args, timeout: float = DB_TIMEOUT):
         raise CheckoutFailed("database_unavailable") from exc
 
 
-async def call(dependency: str, url: str, deadline: Deadline, **kwargs) -> httpx.Response:
-    """POST to Payment or Inventory with a per-attempt timeout, bounded retries, and backoff.
+async def call(dependency: str, url: str, deadline: Deadline | None, **kwargs) -> httpx.Response:
+    """POST with a per-attempt timeout and capped backoff. Payment has no overall deadline.
 
     Returns the first non-retryable response. Raises CheckoutFailed("<dependency>_timeout" or
     "<dependency>_unavailable") when attempts or the deadline run out.
     """
     timed_out = False
-    for attempt in range(MAX_ATTEMPTS):
-        budget = min(ATTEMPT_TIMEOUT, deadline.remaining())
+    backoff = BACKOFF_BASE
+    attempts = count() if deadline is None else range(MAX_ATTEMPTS)
+    for attempt in attempts:
+        budget = ATTEMPT_TIMEOUT if deadline is None else min(ATTEMPT_TIMEOUT, deadline.remaining())
         if budget <= 0:
             break
         try:
@@ -218,13 +224,56 @@ async def finalize(order_id: str, status: str, error: str | None, release: bool,
             delay = min(delay * 2, 2.0)
 
 
-def start_finalizer(order_id: str, status: str, error: str | None, release: bool, charge_id: int | None = None):
-    task = asyncio.create_task(finalize(order_id, status, error, release, charge_id))
-    finalizers[order_id] = task
-    task.add_done_callback(lambda _: finalizers.pop(order_id, None) if finalizers.get(order_id) is task else None)
+def start_order_task(order_id: str, work):
+    task = asyncio.create_task(work)
+    order_tasks[order_id] = task
+    task.add_done_callback(lambda _: order_tasks.pop(order_id, None) if order_tasks.get(order_id) is task else None)
     return task
 
 
+async def save_payment(order_id: str, error: str | None = None, charge_id: int | None = None) -> bool:
+    delay = BACKOFF_BASE
+    while True:
+        try:
+            saved = await db(
+                "fetchval",
+                """UPDATE orders SET payment_started = TRUE, error = COALESCE($2, error),
+                                     charge_id = COALESCE($3, charge_id), updated_at = now()
+                   WHERE id = $1 AND status = 'PENDING' RETURNING id""",
+                order_id, error, charge_id,
+            )
+            return saved is not None
+        except CheckoutFailed:
+            await asyncio.sleep(delay)
+            delay = min(delay * 2, 2.0)
+
+
+async def process_payment(order_id: str, amount: Decimal, *, started: bool = False,
+                          error: str | None = None, charge_id: int | None = None,
+                          outcome: asyncio.Future[tuple[int | None, str | None]] | None = None) -> JSONResponse:
+    if not started:
+        # Record that stock is reserved before issuing a charge that could outlive this process.
+        if not await save_payment(order_id):
+            return failure(order_id, "internal_error")
+    if error is None and charge_id is None:
+        try:
+            charge_id = await charge(order_id, amount)
+        except CheckoutFailed as exc:
+            error = exc.code
+        except (ValueError, KeyError, TypeError):
+            error = "internal_error"
+        # Save the outcome before settlement so a restart cannot retry a recorded decline.
+        if not await save_payment(order_id, error, charge_id):
+            return failure(order_id, "internal_error")
+        if outcome is not None:
+            outcome.set_result((charge_id, error))
+    if error is not None:
+        await finalize(order_id, "FAILED", error, release=True, charge_id=None)
+        return failure(order_id, error)
+    await finalize(order_id, "CONFIRMED", None, release=False, charge_id=charge_id)
+    return JSONResponse({"order_id": order_id, "status": "CONFIRMED", "charge_id": charge_id})
+
+
 async def reaper() -> None:
     """Fail PENDING orders that no request or finalizer is working on (e.g. an insert that landed late)."""
     while True:
@@ -394,18 +445,19 @@ async def checkout(req: CheckoutRequest, idempotency_key: str | None = Header(de
     except CheckoutFailed as exc:
         # A timed-out reserve may still have reserved stock, so release unless Inventory said no.
         rejected = exc.code in ("out_of_stock", "unknown_sku")
-        return await finish(order_id, "FAILED", exc.code, deadline, release=not rejected)
+        return await fail_checkout(order_id, exc.code, deadline, release=not rejected)
     except Exception:
-        return await finish(order_id, "FAILED", "internal_error", deadline, release=True)
+        return await fail_checkout(order_id, "internal_error", deadline, release=True)
 
+    outcome = asyncio.get_running_loop().create_future()
+    task = start_order_task(order_id, process_payment(order_id, req.amount, outcome=outcome))
     try:
-        paid = await charge(order_id, req.amount, deadline)
-    except CheckoutFailed as exc:
-        return await finish(order_id, "FAILED", exc.code, deadline, release=True)
-    except Exception:
-        return await finish(order_id, "FAILED", "internal_error", deadline, release=True)
-
-    return await finish(order_id, "CONFIRMED", None, deadline, charge_id=paid["charge_id"])
+        return await asyncio.wait_for(asyncio.shield(task), timeout=max(deadline.remaining(), 0))
+    except TimeoutError:
+        charge_id, error = outcome.result() if outcome.done() else (None, None)
+        if error is not None:
+            return failure(order_id, error)
+        return JSONResponse({"order_id": order_id, "status": "PENDING", "charge_id": charge_id}, status_code=202)
 
 
 @app.get("/orders/{order_id}")
@@ -32,8 +31,9 @@ INVENTORY_URL = os.environ.get("INVENTORY_URL", "http://toxiproxy:18002")
 NOTIFICATION_URL = os.environ.get("NOTIFICATION_URL", "http://toxiproxy:18003")
 
 ATTEMPT_TIMEOUT = 1.0       # seconds per call to Payment or Inventory
-MAX_ATTEMPTS = 3            # tries per call, including the first
-BACKOFF_BASE = 0.1          # seconds; before retry n we wait BACKOFF_BASE * 2**n, +-50% jitter
+MAX_ATTEMPTS = 3            # tries per Inventory call, including the first
+BACKOFF_BASE = 0.1          # seconds, before jitter
+MAX_RETRY_BACKOFF = 1.6     # seconds, before jitter
 CHECKOUT_DEADLINE = 2.5     # seconds; every checkout answers within this
 DB_TIMEOUT = 1.0            # seconds per DB statement (including getting a connection)
 STALE_PENDING_AFTER = 3.0   # seconds; the reaper fails older PENDING orders that nobody is finishing
@@ -150,11 +155,12 @@ async def call(dependency: str, url: str, deadline: Deadline, **kwargs) -> httpx
             timed_out = True
         except httpx.TransportError:
             timed_out = False
-        if attempt + 1 < MAX_ATTEMPTS:
-            delay = BACKOFF_BASE * 2**attempt * random.uniform(0.5, 1.5)
-            if delay >= deadline.remaining():
+        if deadline is None or attempt + 1 < MAX_ATTEMPTS:
+            delay = backoff * random.uniform(0.5, 1.5)
+            if deadline is not None and delay >= deadline.remaining():
                 break
             await asyncio.sleep(delay)
+            backoff = min(backoff * 2, MAX_RETRY_BACKOFF)
     raise CheckoutFailed(f"{dependency}_{'timeout' if timed_out else 'unavailable'}")
 
 
@@ -4,13 +4,11 @@ Checkout: create a PENDING order -> reserve stock (Inventory) -> charge (Payment
 
 Reliability behaviour:
   - every call to Payment, Inventory, and the orders DB goes through Toxiproxy and has a timeout
-  - at most MAX_ATTEMPTS tries per dependency call, exponential backoff with jitter, retrying only
-    timeouts, connection errors, and 502/503/504
-  - the client always gets an answer within CHECKOUT_DEADLINE seconds
+  - inventory calls have bounded retries; payment retries temporary failures with capped backoff
+  - the client gets an answer within CHECKOUT_DEADLINE seconds, with 202 if payment or settlement is pending
   - every retry of a charge sends the same Payment Idempotency-Key, so it is never applied twice
   - a failed checkout releases its reservation
-  - no order stays PENDING: finishing an order (commit/release + final status) runs as a background
-    task that retries until it succeeds, and a reaper fails PENDING orders that nobody is finishing
+  - pending payments and their settlement resume on restart; a reaper fails abandoned reservations
 """
 import asyncio
 import os
```
