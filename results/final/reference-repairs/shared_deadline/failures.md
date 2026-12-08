# Property failures

## P4 `test_p4_payment_503_burst_bounded_retries`: REPRODUCIBLE FAILURE (failed twice)

First run: `AssertionError: Payment received 5 attempts (checkout returned 503)
assert 5 <= 3`

Re-run: `AssertionError: Payment received 5 attempts (checkout returned 503)
assert 5 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 1.512,
      "body": {
        "error": "payment_unavailable",
        "order_id": "8c7178b98f744907b293d61ccadca1f1",
        "status": "FAILED"
      }
    }
  },
  {
    "call": "attempts",
    "result": 5
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:48076 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44996 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:45012 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45026 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:45036 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:57086 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:57090 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:57104 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57120 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57126 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:48076 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:48076 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37456 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37456 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60660 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37456 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:37456 - "POST /admin/reset HTTP/1.1" 200 OK
```
