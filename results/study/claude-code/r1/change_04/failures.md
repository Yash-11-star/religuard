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
      "elapsed_s": 0.446,
      "body": {
        "order_id": "b8d13d95a09540558db1994944838c4e",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60306 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60314 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60320 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60332 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37554 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34398 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34400 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34412 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:44546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60758 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:31256 - "GET /orders/07dbf194b27143b3956ad68ebe85f80c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"d9287869364b45ebbb40cc39a6c189f9","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"88c3fcd08f654313b1c89888fe445c14","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.117,
      "body": {
        "order_id": "d9287869364b45ebbb40cc39a6c189f9",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60306 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60314 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60320 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60332 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37554 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34398 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34400 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34412 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:44546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60758 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:31256 - "GET /orders/07dbf194b27143b3956ad68ebe85f80c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60770 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:63301 - "GET /orders/88c3fcd08f654313b1c89888fe445c14 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"bd2d8a9d98c8480d9aa86f07dcb02334","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"187e885f55684d019d6cc971b6c0c64b","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.286,
      "body": {
        "order_id": "bd2d8a9d98c8480d9aa86f07dcb02334",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60314 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60320 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60332 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37554 - "GET /orders/190b56bcdc594ef8b5e6c6479a1d6985 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34398 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34400 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34412 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:44546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34414 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44546 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60758 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:31256 - "GET /orders/07dbf194b27143b3956ad68ebe85f80c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48908 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60770 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:63301 - "GET /orders/88c3fcd08f654313b1c89888fe445c14 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49679 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36654 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36654 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36654 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:63750 - "GET /orders/187e885f55684d019d6cc971b6c0c64b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36654 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `AssertionError: Payment received 10 attempts (checkout returned 202)
assert 10 <= 3`

Re-run: `AssertionError: Payment received 11 attempts (checkout returned 202)
assert 11 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.357,
      "body": {
        "order_id": "042a56a0f13d4b2bb0344122e0a246d2",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "settle",
    "result": "PENDING"
  },
  {
    "call": "attempts",
    "result": 10
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46694 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46702 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46704 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34464 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34466 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34482 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34490 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34506 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47954 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54756 - "GET /orders/987963a9090040d8b925902f1e90b16a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59560 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"190b56bcdc594ef8b5e6c6479a1d6985","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"11f998ddcace43d098c374c28b0e1ccd","status":"PENDING","charge_id":null}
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
      "elapsed_s": 0.447,
      "body": {
        "order_id": "190b56bcdc594ef8b5e6c6479a1d6985",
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
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36830 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36846 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36862 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54334 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54350 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44558 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53160 - "GET /orders/11f998ddcace43d098c374c28b0e1ccd HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44973 - "POST /admin/reset HTTP/1.1" 200 OK
```

