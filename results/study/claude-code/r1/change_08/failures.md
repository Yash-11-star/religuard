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
      "elapsed_s": 0.428,
      "body": {
        "order_id": "abf751311fcd4f7187539d8e7f7ceaf0",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48992 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51076 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38182 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51478 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51494 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51496 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43620 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23247 - "GET /orders/5dd47f3fe4454e8585b73a8f2514a49e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54538 - "GET /health HTTP/1.1" 200 OK
```

## P11 `test_p11_crashed_dependency_fails_fast_then_recovers[inventory]`: REGRESSION (failed twice)

First run: `AssertionError: answered in 7.01s while inventory was dead
assert 7.0142382920003 <= 3.0`

Re-run: `AssertionError: answered in 7.02s while inventory was dead
assert 7.023469207999369 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 7.014,
      "body": {
        "error": "inventory_unavailable",
        "order_id": "3ce04d09803b4db7a49ab91df8368636",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51076 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38182 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51478 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51494 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51496 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43620 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23247 - "GET /orders/5dd47f3fe4454e8585b73a8f2514a49e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54538 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54572 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46271 - "GET /orders/4dc0ba9208244737a0a791186282d4ed HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: answered in 6.62s
assert 6.617170041999998 <= 3.0`

Re-run: `AssertionError: answered in 6.62s
assert 6.619430916000056 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 6.617,
      "body": {
        "order_id": "cf379d80b38b4bb1af40c4208fa9e5a0",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38182 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51478 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51494 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51496 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43620 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23247 - "GET /orders/5dd47f3fe4454e8585b73a8f2514a49e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54538 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54572 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46271 - "GET /orders/4dc0ba9208244737a0a791186282d4ed HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47710 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:57190 - "GET /orders/5a61388b1af346919d2951c4af1fcd7a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P2 `test_p2_slow_inventory_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: answered in 7.01s
assert 7.005045125000834 <= 3.0`

Re-run: `AssertionError: answered in 7.02s
assert 7.018665540999791 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 504,
      "elapsed_s": 7.005,
      "body": {
        "error": "inventory_timeout",
        "order_id": "744b6b8f1ff249f58520bbdd01a097ee",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38182 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51478 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51494 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51496 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43620 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23247 - "GET /orders/5dd47f3fe4454e8585b73a8f2514a49e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54538 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54572 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46271 - "GET /orders/4dc0ba9208244737a0a791186282d4ed HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47710 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:57190 - "GET /orders/5a61388b1af346919d2951c4af1fcd7a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47712 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47714 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46810 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:25199 - "GET /orders/010ba96f8bbe40d195b1d7825b6d845c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"3adcab40eccc452885afe9f6d7055ba4","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"4ca8c84c2f5f467582850bd508c467ce","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.324,
      "body": {
        "order_id": "3adcab40eccc452885afe9f6d7055ba4",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38182 - "GET /orders/4fbae80b1776424d9bdc8f3d978de1c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51478 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51494 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51496 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43620 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33010 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23247 - "GET /orders/5dd47f3fe4454e8585b73a8f2514a49e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35625 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54538 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54572 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46271 - "GET /orders/4dc0ba9208244737a0a791186282d4ed HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23588 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47710 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:57190 - "GET /orders/5a61388b1af346919d2951c4af1fcd7a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63054 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47712 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47714 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46810 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:25199 - "GET /orders/010ba96f8bbe40d195b1d7825b6d845c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29736 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:56321 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:56321 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:56321 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:45544 - "GET /orders/4ca8c84c2f5f467582850bd508c467ce HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:56321 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `AssertionError: Payment received 11 attempts (checkout returned 202)
assert 11 <= 3`

Re-run: `AssertionError: Payment received 11 attempts (checkout returned 202)
assert 11 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.324,
      "body": {
        "order_id": "72b40070ab5c491ca2df827adfc72cdd",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "settle",
    "result": "CONFIRMED"
  },
  {
    "call": "attempts",
    "result": 11
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37734 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37736 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37744 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37756 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36572 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54479 - "GET /orders/2e40f633d62845a6be170166e13f23aa HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49125 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"4fbae80b1776424d9bdc8f3d978de1c5","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"923c0115810f4b88827ae82483295d2b","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Measured (first run):

```json
[
  {
    "call": "stock",
    "result": {
      "sku": "SKU-1",
      "available": 100,
      "reserved": 0
    }
  },
  {
    "call": "checkout",
    "kwargs": {
      "qty": 3
    },
    "result": {
      "status": 202,
      "elapsed_s": 0.301,
      "body": {
        "order_id": "4fbae80b1776424d9bdc8f3d978de1c5",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "settle",
    "kwargs": {
      "timeout": 30.0
    },
    "result": "PENDING"
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51788 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49554 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49574 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49588 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47460 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53955 - "GET /orders/923c0115810f4b88827ae82483295d2b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28444 - "POST /admin/reset HTTP/1.1" 200 OK
```

