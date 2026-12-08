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
      "elapsed_s": 2.512,
      "body": {
        "order_id": "a6471e8018a24e3fb34fe32fbd0e3210",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41898 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42823 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41922 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:41930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:59434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59462 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59476 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59480 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35404 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:35420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35428 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:35432 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47476 - "GET /orders/1a7f1268490d4555b783ced6bc0c2d70 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"9ea2b7a3389a40aeafd4a6d7906e36ce","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"723986d626df4cc4a76b658fe090f3b9","status":"PENDING","charge_id":null}
assert 202 >= 500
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
        "order_id": "9ea2b7a3389a40aeafd4a6d7906e36ce",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41898 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42823 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41922 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:41930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:59434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59462 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59476 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59480 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35404 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:35420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35428 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:35432 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47476 - "GET /orders/1a7f1268490d4555b783ced6bc0c2d70 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:16605 - "GET /orders/723986d626df4cc4a76b658fe090f3b9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"5d8edca207cf4a2584f8bef6dd65c472","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"949263e942764bf7860ca1b856a0f461","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.511,
      "body": {
        "order_id": "5d8edca207cf4a2584f8bef6dd65c472",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41906 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42823 - "GET /orders/c088bfbd446141d4a151229f63820dbc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41922 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:41930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:59434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59448 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59462 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59476 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59480 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35404 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:35420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35428 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:35432 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47476 - "GET /orders/1a7f1268490d4555b783ced6bc0c2d70 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:16605 - "GET /orders/723986d626df4cc4a76b658fe090f3b9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40235 - "GET /orders/949263e942764bf7860ca1b856a0f461 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.512,
      "body": {
        "order_id": "c09ed50c28fe4bb39aff30a90f009e95",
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
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:35420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40289 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35428 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:35432 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47476 - "GET /orders/1a7f1268490d4555b783ced6bc0c2d70 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33486 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:16605 - "GET /orders/723986d626df4cc4a76b658fe090f3b9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:63024 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:40235 - "GET /orders/949263e942764bf7860ca1b856a0f461 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53738 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41338 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41348 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41710 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41720 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41732 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25006 - "GET /orders/e43290edd9c64a9eb7d1f067366d93f9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:32210 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"c088bfbd446141d4a151229f63820dbc","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"7c161ba047be40fa9b33d116f28ca238","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.507,
      "body": {
        "order_id": "c088bfbd446141d4a151229f63820dbc",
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
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56136 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56140 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56154 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56162 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56166 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39608 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39614 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39630 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39634 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44483 - "GET /orders/7c161ba047be40fa9b33d116f28ca238 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20256 - "POST /admin/reset HTTP/1.1" 200 OK
```

