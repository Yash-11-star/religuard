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
      "elapsed_s": 2.506,
      "body": {
        "order_id": "c25d17efc94a4b3cb77556e62b815286",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58544 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58429 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58922 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:58936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43642 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37528 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30353 - "GET /orders/ec94928c20274ca6ad8374e3f85e7966 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"40e2be0c86fe486d8434863e9682a12a","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"c80feb1ed6fa44f69c9c05544d967127","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.516,
      "body": {
        "order_id": "40e2be0c86fe486d8434863e9682a12a",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58544 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58429 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58922 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:58936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43642 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37528 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30353 - "GET /orders/ec94928c20274ca6ad8374e3f85e7966 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37532 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:38184 - "GET /orders/c80feb1ed6fa44f69c9c05544d967127 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"8808578b230f4d729d4bef831dc7ed30","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"8267493582044ffa8da3eac9178f970b","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.508,
      "body": {
        "order_id": "8808578b230f4d729d4bef831dc7ed30",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58429 - "GET /orders/a993e3a8a7374aa2b8d333da118e88c4 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58896 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:58922 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:58936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:43618 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43632 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43642 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37528 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30353 - "GET /orders/ec94928c20274ca6ad8374e3f85e7966 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37532 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:38184 - "GET /orders/c80feb1ed6fa44f69c9c05544d967127 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37544 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37558 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:48162 - "GET /orders/8267493582044ffa8da3eac9178f970b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.513,
      "body": {
        "order_id": "c4c23593fa124ed3939ea870ed066b9d",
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
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32397 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37528 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30353 - "GET /orders/ec94928c20274ca6ad8374e3f85e7966 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60171 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37532 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:38184 - "GET /orders/c80feb1ed6fa44f69c9c05544d967127 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30672 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37544 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37558 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:48162 - "GET /orders/8267493582044ffa8da3eac9178f970b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47135 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37574 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39730 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39740 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39750 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39756 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52109 - "GET /orders/253769cda63a4372a11c9639df12ddec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52935 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"a993e3a8a7374aa2b8d333da118e88c4","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"46e8705fb5b34c1188fe9ce6b796ee73","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.51,
      "body": {
        "order_id": "a993e3a8a7374aa2b8d333da118e88c4",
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
order-1  | INFO:     127.0.0.1:36966 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36974 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36984 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54990 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55006 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55014 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55018 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55034 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49514 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48874 - "GET /orders/46e8705fb5b34c1188fe9ce6b796ee73 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38734 - "POST /admin/reset HTTP/1.1" 200 OK
```

