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
      "elapsed_s": 0.333,
      "body": {
        "order_id": "a0de9b2994fe404785795668140890d4",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37584 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37548 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37610 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34758 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:34774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34788 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34040 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34048 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:49653 - "GET /orders/6f18a95c4ae347bfaf0c1686d2888311 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34052 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"52672f09a3bc4d4884e519f8af63201a","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"04de231f83dc4adc89f6a2d9607ddee6","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.107,
      "body": {
        "order_id": "52672f09a3bc4d4884e519f8af63201a",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37548 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37610 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34758 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:34774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34788 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34040 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34048 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:49653 - "GET /orders/6f18a95c4ae347bfaf0c1686d2888311 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34052 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34056 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52552 - "GET /orders/04de231f83dc4adc89f6a2d9607ddee6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"00b51215d30e4fb68798b723946b6187","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"b0964a36fd5d4d0594d4d2145d3a2c0e","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.387,
      "body": {
        "order_id": "00b51215d30e4fb68798b723946b6187",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37596 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:37548 - "GET /orders/55d1ee3590514c6f82c823c1e8b03cee HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37610 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34758 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:34774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:34788 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34040 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:27650 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27650 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34048 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:49653 - "GET /orders/6f18a95c4ae347bfaf0c1686d2888311 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34052 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47822 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34056 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52552 - "GET /orders/04de231f83dc4adc89f6a2d9607ddee6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59566 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55133 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55133 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55133 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:48340 - "GET /orders/b0964a36fd5d4d0594d4d2145d3a2c0e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55133 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 0.446,
      "body": {
        "order_id": "db4257b0134a486da23589c8c69ad5d7",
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
order-1  | INFO:     127.0.0.1:56258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56262 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56278 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56290 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37910 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37942 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37948 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20448 - "GET /orders/fa792da2013d4f1baebcf64c8c8dbf3f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59307 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"55d1ee3590514c6f82c823c1e8b03cee","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"0e2a4e3cae5f471c8accc465881a136b","status":"PENDING","charge_id":null}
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
      "elapsed_s": 0.341,
      "body": {
        "order_id": "55d1ee3590514c6f82c823c1e8b03cee",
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
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43812 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43822 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43838 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43852 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33590 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33594 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33610 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33614 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53505 - "GET /orders/0e2a4e3cae5f471c8accc465881a136b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38848 - "POST /admin/reset HTTP/1.1" 200 OK
```

