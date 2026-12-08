# Property failures

## P1 `test_p1_slow_payment_gives_error_within_3s`: flaky (failed, then passed on re-run; not a regression)

First run: `AssertionError: answered in 3.30s
assert 3.304637250000269 <= 3.0`

Re-run: passed

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 504,
      "elapsed_s": 3.305,
      "body": {
        "error": "payment_timeout",
        "order_id": "692a451bc7ad4d96bc465480b0e933b7",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44226 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44238 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44244 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38633 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:50536 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50538 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:50544 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:50552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50562 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36866 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28954 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28954 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36999 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36999 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36872 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36876 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36999 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:36999 - "POST /admin/reset HTTP/1.1" 200 OK
```

