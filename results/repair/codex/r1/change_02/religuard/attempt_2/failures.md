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
      "elapsed_s": 2.509,
      "body": {
        "order_id": "cdff31d569364678a8125442b5ec01c4",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58172 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34119 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38934 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38942 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38974 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49868 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49880 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49892 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49898 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55001 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:61473 - "GET /orders/66f7332cd81745ba908b6d124e3f2535 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"4584c2bf3c9a4b419461aca27f5a507a","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"310a60ba4e8d496dab03df36c53752d2","status":"PENDING","charge_id":null}
assert 202 >= 500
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
        "order_id": "4584c2bf3c9a4b419461aca27f5a507a",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34119 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38934 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38942 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38974 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49868 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49880 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49892 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49898 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55001 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:61473 - "GET /orders/66f7332cd81745ba908b6d124e3f2535 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53881 - "GET /orders/310a60ba4e8d496dab03df36c53752d2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"b96072dd803f4be1ba803ac55da8f76e","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"39800aef6b764e65b008c0fb9baaaacc","status":"PENDING","charge_id":null}
assert 202 == 503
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
        "order_id": "b96072dd803f4be1ba803ac55da8f76e",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:58186 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38926 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34119 - "GET /orders/b0bef12531a94306ab3601eb0f3042e6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38934 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:38942 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:38958 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38974 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49868 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49880 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:49892 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:49898 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55001 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:61473 - "GET /orders/66f7332cd81745ba908b6d124e3f2535 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53881 - "GET /orders/310a60ba4e8d496dab03df36c53752d2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41692 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:18215 - "GET /orders/39800aef6b764e65b008c0fb9baaaacc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.507,
      "body": {
        "order_id": "4e80dc83eb7c4c8392ea18ce409af76c",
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
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49908 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:55001 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:55001 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41646 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:61473 - "GET /orders/66f7332cd81745ba908b6d124e3f2535 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54694 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41668 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41676 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53881 - "GET /orders/310a60ba4e8d496dab03df36c53752d2 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25801 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41692 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:18215 - "GET /orders/39800aef6b764e65b008c0fb9baaaacc HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43764 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43768 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43810 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:17437 - "GET /orders/360bbe15155e46ecb13d68163993c825 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52394 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"b0bef12531a94306ab3601eb0f3042e6","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"e004424184c7468bb709c0d441e6784a","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.512,
      "body": {
        "order_id": "b0bef12531a94306ab3601eb0f3042e6",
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
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54386 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60408 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60424 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60436 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60438 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60444 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38548 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:16176 - "GET /orders/e004424184c7468bb709c0d441e6784a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53744 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38560 - "GET /health HTTP/1.1" 200 OK
```

