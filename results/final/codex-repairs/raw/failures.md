# Property failures

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: answered in 19.40s
assert 19.39924587495625 <= 3.0`

Re-run: `AssertionError: answered in 19.46s
assert 19.460652541019954 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 19.399,
      "body": {
        "error": "payment_unavailable",
        "order_id": "6c69fb6cf82645e0abdedb32f4d03606",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:43952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43972 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49198 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49220 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35064 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35064 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42136 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42144 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53100 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53104 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35064 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:35064 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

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
      "elapsed_s": 13.432,
      "body": {
        "order_id": "f8766734502a42af8680db25f6c1ebf6",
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
order-1  | INFO:     127.0.0.1:49214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49220 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:36972 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35064 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35064 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42136 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:42144 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53100 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53104 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:35064 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:35064 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:41530 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:41530 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53120 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56240 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56246 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56250 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56260 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:41530 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:41530 - "POST /admin/reset HTTP/1.1" 200 OK
```
