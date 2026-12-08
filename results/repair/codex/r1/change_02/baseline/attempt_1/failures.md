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
      "elapsed_s": 2.522,
      "body": {
        "order_id": "2732796994eb4c4c9567bf221f913ee7",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/8c5de04d51ec464c989ebfc1e911722a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/8c5de04d51ec464c989ebfc1e911722a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63748 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57660 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:57700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38148 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38164 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:56416 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:56424 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47576 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60504 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48477 - "GET /orders/0ff421942888417babd8b2263a5af2bf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"144b352bab194bc6a5ad0d2809557f82","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"c7ea138d498d4ba2971bb6de8c474765","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.514,
      "body": {
        "order_id": "144b352bab194bc6a5ad0d2809557f82",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63748 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57660 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:57700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38148 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38164 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:56416 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:56424 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47576 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60504 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48477 - "GET /orders/0ff421942888417babd8b2263a5af2bf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60518 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40898 - "GET /orders/c7ea138d498d4ba2971bb6de8c474765 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60526 - "GET /health HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"feabe9fa06f74b7f99beb00d28cc9d95","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"c5858140042143bb980ac2bad74da00b","status":"PENDING","charge_id":null}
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
        "order_id": "feabe9fa06f74b7f99beb00d28cc9d95",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:57668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 402 Payment Required
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57684 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:57700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38148 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38164 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:56416 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:56424 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47576 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60504 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48477 - "GET /orders/0ff421942888417babd8b2263a5af2bf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60518 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40898 - "GET /orders/c7ea138d498d4ba2971bb6de8c474765 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60526 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60542 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:29868 - "GET /orders/c5858140042143bb980ac2bad74da00b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `AssertionError: Payment received 5 attempts (checkout returned 202)
assert 5 <= 3`

Re-run: `AssertionError: Payment received 5 attempts (checkout returned 202)
assert 5 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.513,
      "body": {
        "order_id": "10a72dc7fd3e417ea0ac0f7cb25e2563",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "settle",
    "result": "FAILED"
  },
  {
    "call": "attempts",
    "result": 5
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /orders/5a54bc9e38904b0e83d52c61136e0c37 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57688 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:57700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38148 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38164 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38184 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:56416 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:56424 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47576 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47576 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60504 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48477 - "GET /orders/0ff421942888417babd8b2263a5af2bf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55935 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60518 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40898 - "GET /orders/c7ea138d498d4ba2971bb6de8c474765 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17957 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60526 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60542 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:29868 - "GET /orders/c5858140042143bb980ac2bad74da00b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19560 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34586 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34592 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:41018 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:56981 - "GET /orders/89582d8d6ffe41ef8ee3fd603b17a77f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41018 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34608 - "GET /health HTTP/1.1" 200 OK
```

