# Property failures

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"713ac01743714e2c8afe2c0c64bebd99","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"39a6ef0b49464471a1a5aca375b636e8","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.513,
      "body": {
        "order_id": "713ac01743714e2c8afe2c0c64bebd99",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/9a6172ea64ca4df29b74112955bee7b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/9a6172ea64ca4df29b74112955bee7b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/9a6172ea64ca4df29b74112955bee7b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19019 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50190 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50200 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54946 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:54948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51660 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51670 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51852 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:37897 - "GET /orders/39a6ef0b49464471a1a5aca375b636e8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"666e461cdc1a454ea9a90864a5e1e1ff","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"7c77ce008e2a445caf0c96a61f398db2","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.504,
      "body": {
        "order_id": "666e461cdc1a454ea9a90864a5e1e1ff",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19019 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50190 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50200 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54946 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:54948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51660 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51670 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51852 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:37897 - "GET /orders/39a6ef0b49464471a1a5aca375b636e8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51868 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41681 - "GET /orders/7c77ce008e2a445caf0c96a61f398db2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 1.589,
      "body": {
        "error": "payment_unavailable",
        "order_id": "e130d9a8b9424f9d9fdd12460fd07883",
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
order-1  | INFO:     127.0.0.1:50186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50190 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50200 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /orders/142a8a3e6a594555bf3a70cbf3fc0ef6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54946 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:54948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54952 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51660 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:51670 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55867 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51852 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:37897 - "GET /orders/39a6ef0b49464471a1a5aca375b636e8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42637 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51868 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41681 - "GET /orders/7c77ce008e2a445caf0c96a61f398db2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42046 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46915 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46915 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51878 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46915 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:49725 - "GET /orders/67f4da9884bc424fb597404f80922cec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46915 - "POST /admin/reset HTTP/1.1" 200 OK
```

