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
      "elapsed_s": 1.43,
      "body": {
        "order_id": "67cc0fcecb144eb1baba01ce52930ff5",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46120 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46128 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46130 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46136 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63974 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52154 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52162 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52172 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52174 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55918 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39614 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33294 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:39622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39630 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43234 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22109 - "GET /orders/e91c9d524a6e4e07b79c93c2efa956ba HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45104 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"459b97cd2d7a4920996069a403eb8a34","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"2af9eb64d5ce4d86a9a6b7be78961201","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.292,
      "body": {
        "order_id": "459b97cd2d7a4920996069a403eb8a34",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46136 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63974 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52154 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52162 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52172 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52174 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55918 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39614 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33294 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:39622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39630 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43234 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22109 - "GET /orders/e91c9d524a6e4e07b79c93c2efa956ba HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45104 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43236 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54084 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54090 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44598 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59610 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59612 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:35784 - "GET /orders/2af9eb64d5ce4d86a9a6b7be78961201 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57372 - "GET /health HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"dcea88cc56ec484692763bfdf4326c8f","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"2ef6fc955d1b4275a2609b707a3648ac","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.481,
      "body": {
        "order_id": "dcea88cc56ec484692763bfdf4326c8f",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:63974 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52154 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52162 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52172 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52174 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55918 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39614 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33294 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:39622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39630 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43234 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22109 - "GET /orders/e91c9d524a6e4e07b79c93c2efa956ba HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45104 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43236 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54084 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54090 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44598 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59610 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59612 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:35784 - "GET /orders/2af9eb64d5ce4d86a9a6b7be78961201 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61092 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57372 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57380 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:57390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38120 - "GET /orders/2ef6fc955d1b4275a2609b707a3648ac HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `httpx.HTTPStatusError: Server error '500 Internal Server Error' for url 'http://localhost:8001/admin/reset'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/500`

Re-run: `AssertionError: Payment received 10 attempts (checkout returned 202)
assert 10 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 4.757,
      "body": {
        "order_id": "d2f37c9c1c814f0a82c6cb390c3e0b57",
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
order-1  | INFO:     192.168.65.1:61092 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57372 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57380 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:57390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38120 - "GET /orders/2ef6fc955d1b4275a2609b707a3648ac HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24616 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36082 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36090 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:62001 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36654 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36670 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36682 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36696 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58278 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33521 - "GET /orders/f465d37e52584a43b3a774f957b116ff HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40065 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"e8282766cb454e1286a7e73fb8b53309","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"c0af08e93a5b4731ac0e2615d473f302","status":"PENDING","charge_id":null}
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
      "elapsed_s": 0.475,
      "body": {
        "order_id": "e8282766cb454e1286a7e73fb8b53309",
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
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59652 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45516 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45524 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45536 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45538 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36028 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36034 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17367 - "GET /orders/c0af08e93a5b4731ac0e2615d473f302 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58951 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P11 `test_p11_crashed_dependency_fails_fast_then_recovers[inventory]`: flaky (failed, then passed on re-run; not a regression)

First run: `AssertionError: answered in 8.39s while inventory was dead
assert 8.391739791999498 <= 3.0`

Re-run: passed

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 504,
      "elapsed_s": 8.392,
      "body": {
        "error": "inventory_timeout",
        "order_id": "12f680838b32452981932998b17487ac",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46130 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46136 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63974 - "GET /orders/e8282766cb454e1286a7e73fb8b53309 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52154 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52162 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52172 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52174 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:60343 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60343 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:24920 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55918 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39614 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33294 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:39622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39630 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43234 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22109 - "GET /orders/e91c9d524a6e4e07b79c93c2efa956ba HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45104 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43236 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54084 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54090 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22211 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44598 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22708 - "POST /admin/reset HTTP/1.1" 200 OK
```

