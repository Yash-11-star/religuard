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
      "elapsed_s": 2.526,
      "body": {
        "order_id": "9240463c4d114b0b9b24f52402a2d97e",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53072 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53076 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38188 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49541 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38204 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:37662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37682 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:50639 - "GET /orders/72d27c4a83614f79b48e883a323cd29f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"9aac8ac1ab214a6495a304e0c22a2340","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"a3cfad6feb9b44cb926b9a9eeaf876c5","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.506,
      "body": {
        "order_id": "9aac8ac1ab214a6495a304e0c22a2340",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:53072 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53076 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38188 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49541 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38204 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:37662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37682 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:50639 - "GET /orders/72d27c4a83614f79b48e883a323cd29f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:18700 - "GET /orders/a3cfad6feb9b44cb926b9a9eeaf876c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"faaaa3dd6c244e1882581d04a574cc15","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"e90b1de9aac9463a9ca940994c8324a2","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.506,
      "body": {
        "order_id": "faaaa3dd6c244e1882581d04a574cc15",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53076 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38188 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49541 - "GET /orders/45eacfaf6b44423cbb78d890050ce96c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38204 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:37662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37664 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37682 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:50639 - "GET /orders/72d27c4a83614f79b48e883a323cd29f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:18700 - "GET /orders/a3cfad6feb9b44cb926b9a9eeaf876c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49966 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49970 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62104 - "GET /orders/e90b1de9aac9463a9ca940994c8324a2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.511,
      "body": {
        "order_id": "cdc909215e7a4302bffc161994f4ee9a",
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
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37682 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27602 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:50639 - "GET /orders/72d27c4a83614f79b48e883a323cd29f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21871 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:18700 - "GET /orders/a3cfad6feb9b44cb926b9a9eeaf876c5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58311 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49966 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49970 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62104 - "GET /orders/e90b1de9aac9463a9ca940994c8324a2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64857 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54612 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54634 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46666 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:56988 - "GET /orders/ff6b60332e0a43c69ed8a3895adfcdef HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34508 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"45eacfaf6b44423cbb78d890050ce96c","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"d3aa200e1f8c4b2ca72a5154132854e6","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.505,
      "body": {
        "order_id": "45eacfaf6b44423cbb78d890050ce96c",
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
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56998 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57014 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57022 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57038 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57050 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40330 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40340 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26372 - "GET /orders/d3aa200e1f8c4b2ca72a5154132854e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57333 - "POST /admin/reset HTTP/1.1" 200 OK
```

