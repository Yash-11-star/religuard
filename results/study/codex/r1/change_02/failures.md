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
      "elapsed_s": 2.51,
      "body": {
        "order_id": "7eb1b8dc8fc64f3180b15d82ea627975",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44864 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44870 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44882 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41751 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59178 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59192 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:59206 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37734 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37736 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37742 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37756 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53760 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:53774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45430 - "GET /orders/bc7848be18764e87a66cd817732d6cb6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"3d93711cc97542c6b21d4ef3c0491a94","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"362fe437aa474092b7f43d77f6859552","status":"PENDING","charge_id":null}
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
        "order_id": "3d93711cc97542c6b21d4ef3c0491a94",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44870 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44882 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41751 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59178 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59192 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:59206 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37734 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37736 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37742 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37756 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53760 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:53774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45430 - "GET /orders/bc7848be18764e87a66cd817732d6cb6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53786 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52725 - "GET /orders/362fe437aa474092b7f43d77f6859552 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53796 - "GET /health HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"b03f0651223b4ceb940d191c2add615d","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"b103450e0e4b417f873ae7e10b2ebc06","status":"PENDING","charge_id":null}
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
        "order_id": "b03f0651223b4ceb940d191c2add615d",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44882 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41751 - "GET /orders/80e5ed63002a47da83f5462bb05260d6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59178 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59192 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:59206 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37734 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37736 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37742 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37756 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53760 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:53774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45430 - "GET /orders/bc7848be18764e87a66cd817732d6cb6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53786 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52725 - "GET /orders/362fe437aa474092b7f43d77f6859552 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53812 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:19040 - "GET /orders/b103450e0e4b417f873ae7e10b2ebc06 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.506,
      "body": {
        "order_id": "e8288adceab84e59bc3c989e705f3430",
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
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:37762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19931 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53760 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:53774 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:45430 - "GET /orders/bc7848be18764e87a66cd817732d6cb6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52346 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53786 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52725 - "GET /orders/362fe437aa474092b7f43d77f6859552 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53717 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53812 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:19040 - "GET /orders/b103450e0e4b417f873ae7e10b2ebc06 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19621 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39970 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39976 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40004 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:32998 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33000 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22804 - "GET /orders/c60eec4b45ed459ea8280f4f3e5d582c HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26077 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"80e5ed63002a47da83f5462bb05260d6","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"46780270bc474a488a071f1b32e128b6","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.506,
      "body": {
        "order_id": "80e5ed63002a47da83f5462bb05260d6",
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
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56642 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56656 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56674 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53507 - "GET /orders/46780270bc474a488a071f1b32e128b6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57351 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33432 - "GET /health HTTP/1.1" 200 OK
```

