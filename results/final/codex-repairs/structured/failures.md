# Property failures

## P3 `test_p3_payment_down_gives_clean_503`: REPRODUCIBLE FAILURE (failed twice)

First run: `AssertionError: answered in 19.26s
assert 19.264776082942262 <= 3.0`

Re-run: `AssertionError: answered in 18.83s
assert 18.83116629102733 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 19.265,
      "body": {
        "error": "payment_unavailable",
        "order_id": "e14f547652bb4a48a04575799058a2b1",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:38082 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42898 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42900 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42904 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:42908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34460 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52962 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54618 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34470 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34488 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44714 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44730 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44746 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44752 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54618 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:54618 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58596 - "GET /health HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REPRODUCIBLE FAILURE (failed twice)

First run: `AssertionError: Payment received 11 attempts (checkout returned 200)
assert 11 <= 3`

Re-run: `AssertionError: Payment received 11 attempts (checkout returned 200)
assert 11 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 200,
      "elapsed_s": 12.888,
      "body": {
        "order_id": "a6c625e1926440d0a6c734be1bfc3db2",
        "status": "CONFIRMED",
        "charge_id": 1
      }
    }
  },
  {
    "call": "attempts",
    "result": 11
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34460 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52962 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52962 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54618 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34470 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34488 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44714 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44730 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44746 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44752 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54618 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:54618 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35668 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58612 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58624 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35350 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35668 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35668 - "POST /admin/reset HTTP/1.1" 200 OK
```
