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
      "elapsed_s": 0.423,
      "body": {
        "order_id": "7d0815a4bacf44cc95a4ba5faad4044e",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37788 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37804 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37806 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37980 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47558 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47582 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37338 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47566 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39305 - "GET /orders/c39cb09a0e934c638d807621397709ad HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"9cf69b865a384b7eae4a96cb1f54032e","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"8d1319210fe74c4ab488b75c80af7cc6","status":"PENDING","charge_id":null}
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
        "order_id": "9cf69b865a384b7eae4a96cb1f54032e",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37804 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37806 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37980 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47558 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47582 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37338 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47566 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39305 - "GET /orders/c39cb09a0e934c638d807621397709ad HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62184 - "GET /orders/8d1319210fe74c4ab488b75c80af7cc6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"2e0bc3d5cc1c4c71a554045df4118bd3","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"a47c86978cfe4dba9fcb7c5f4941689e","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.372,
      "body": {
        "order_id": "2e0bc3d5cc1c4c71a554045df4118bd3",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37804 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37806 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37980 - "GET /orders/d327973f21a94cc9a7bcd152cf9bf53b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47558 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47582 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:47596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37338 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:47566 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39305 - "GET /orders/c39cb09a0e934c638d807621397709ad HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55251 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62184 - "GET /orders/8d1319210fe74c4ab488b75c80af7cc6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:48665 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32027 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32027 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32027 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62521 - "GET /orders/a47c86978cfe4dba9fcb7c5f4941689e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32027 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 0.475,
      "body": {
        "order_id": "9565d169b8b44b068c6856c25ed599fc",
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
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50206 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50222 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50226 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47188 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47196 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47206 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47220 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52689 - "GET /orders/0d27dbbd7bcb4354aef092fcace55d97 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51821 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"d327973f21a94cc9a7bcd152cf9bf53b","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"09923aa123dc4e2bba8d42678f47c7f8","status":"PENDING","charge_id":null}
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
      "elapsed_s": 0.281,
      "body": {
        "order_id": "d327973f21a94cc9a7bcd152cf9bf53b",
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
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55386 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55392 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55408 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51416 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51422 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51432 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40766 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:50970 - "GET /orders/09923aa123dc4e2bba8d42678f47c7f8 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53642 - "POST /admin/reset HTTP/1.1" 200 OK
```

