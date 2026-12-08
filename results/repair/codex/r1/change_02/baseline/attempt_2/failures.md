# Property failures

## P11 `test_p11_crashed_dependency_fails_fast_then_recovers[payment]`: REGRESSION (failed twice)

First run: `AssertionError: expected an error while payment is dead, got 202
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error while payment is dead, got 202
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.517,
      "body": {
        "order_id": "64f53760e565454ea194f0c385b620e6",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/4563949e2cd8411a95eae5968e423cb3 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/4563949e2cd8411a95eae5968e423cb3 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64743 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60332 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:55390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:55406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45138 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45142 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27754 - "GET /orders/f6dea2e9c5a74e398eebfb73e71641bb HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"b753e706207b470e88adfe1d321c09ba","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"cf9150670104410089c61297ff32eee4","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.507,
      "body": {
        "order_id": "b753e706207b470e88adfe1d321c09ba",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64743 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60332 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:55390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:55406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45138 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45142 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27754 - "GET /orders/f6dea2e9c5a74e398eebfb73e71641bb HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45158 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45168 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:24385 - "GET /orders/cf9150670104410089c61297ff32eee4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"104be644bcaa4b46a97503b4c585d851","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"6084c1fcff00423fbc13ba27c60dd771","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.511,
      "body": {
        "order_id": "104be644bcaa4b46a97503b4c585d851",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:58636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:55390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:55406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45138 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45142 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27754 - "GET /orders/f6dea2e9c5a74e398eebfb73e71641bb HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45158 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45168 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:24385 - "GET /orders/cf9150670104410089c61297ff32eee4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54716 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52122 - "GET /orders/6084c1fcff00423fbc13ba27c60dd771 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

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
      "elapsed_s": 1.628,
      "body": {
        "error": "payment_unavailable",
        "order_id": "65d1cbafd92a4e2fac710444816303cd",
        "status": "FAILED"
      }
    }
  },
  {
    "call": "settle",
    "result": null
  },
  {
    "call": "attempts",
    "result": 5
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /orders/d31f07987bd54ba3a0a43a3ef1c9481c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:55390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:55406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:55426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47418 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45138 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45142 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27754 - "GET /orders/f6dea2e9c5a74e398eebfb73e71641bb HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53735 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45158 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45168 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:24385 - "GET /orders/cf9150670104410089c61297ff32eee4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34109 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54716 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52122 - "GET /orders/6084c1fcff00423fbc13ba27c60dd771 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26121 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25005 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25005 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54730 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25005 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:16501 - "GET /orders/99ba435b5b2a4e77b52cf89e1d65d7e7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25005 - "POST /admin/reset HTTP/1.1" 200 OK
```

