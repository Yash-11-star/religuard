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
      "elapsed_s": 2.552,
      "body": {
        "order_id": "9c3718897fd94490aeea28713a52dd86",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45810 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46240 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46256 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46270 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49254 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46276 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46280 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:36704 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36718 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:36726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38322 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17445 - "GET /orders/d4d9c21a38bc4195bc75415360665b30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"b838ded6bdc7480f852e89a14cd67561","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"70184bb66f17405da67c7642a7ecd609","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.518,
      "body": {
        "order_id": "b838ded6bdc7480f852e89a14cd67561",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46240 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46256 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46270 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49254 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46276 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46280 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:36704 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36718 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:36726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38322 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17445 - "GET /orders/d4d9c21a38bc4195bc75415360665b30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38344 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:36920 - "GET /orders/70184bb66f17405da67c7642a7ecd609 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"7ecb1a7df2294021b8b617f95185e3a9","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"27aa97e80d6241598e11eb2d852fb97e","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.534,
      "body": {
        "order_id": "7ecb1a7df2294021b8b617f95185e3a9",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46240 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46256 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46270 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:49254 - "GET /orders/a4f7aacc86c5440e93490aee9b1d993d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46276 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46280 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36700 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:36704 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36718 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:36726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38322 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17445 - "GET /orders/d4d9c21a38bc4195bc75415360665b30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38344 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:36920 - "GET /orders/70184bb66f17405da67c7642a7ecd609 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23401 - "GET /orders/27aa97e80d6241598e11eb2d852fb97e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.519,
      "body": {
        "order_id": "2e9bad2362d540c383fd85d5d798e787",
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
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59088 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38322 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38336 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17445 - "GET /orders/d4d9c21a38bc4195bc75415360665b30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:40905 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38344 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38360 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:36920 - "GET /orders/70184bb66f17405da67c7642a7ecd609 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17274 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59552 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:23401 - "GET /orders/27aa97e80d6241598e11eb2d852fb97e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39156 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59570 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59584 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59592 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47078 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39579 - "GET /orders/0c709138d8c4454292523913042c0091 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34247 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"a4f7aacc86c5440e93490aee9b1d993d","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"daf707a96c844d449f3a6f3bcdebdfc7","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.511,
      "body": {
        "order_id": "a4f7aacc86c5440e93490aee9b1d993d",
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
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43512 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52318 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52330 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52340 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57516 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57524 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57526 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57540 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29357 - "GET /orders/daf707a96c844d449f3a6f3bcdebdfc7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55478 - "POST /admin/reset HTTP/1.1" 200 OK
```

