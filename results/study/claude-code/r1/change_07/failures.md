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
      "elapsed_s": 0.453,
      "body": {
        "order_id": "7d17637d9fb84b84905845a66291130b",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34428 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44370 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44396 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64533 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40848 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:40856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:40860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40862 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:42987 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56998 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:54914 - "GET /orders/ac23fc7500854885a6348230fed40bb9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"b4f037be8cd54bb0b71127dfb29c4547","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"269ab6980dd043d48af37d36a1059ac0","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.123,
      "body": {
        "order_id": "b4f037be8cd54bb0b71127dfb29c4547",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44370 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44396 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64533 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40848 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:40856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:40860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40862 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:42987 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56998 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:54914 - "GET /orders/ac23fc7500854885a6348230fed40bb9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57008 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57016 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:61819 - "GET /orders/269ab6980dd043d48af37d36a1059ac0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"064cb1e896444059a37738012841aaa5","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"b372ba5f74264cb3a411974753fe8c86","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.241,
      "body": {
        "order_id": "064cb1e896444059a37738012841aaa5",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:44366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44370 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44390 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44396 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:64533 - "GET /orders/ae5348f2bfcc4b31ab72e96dedc89bec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40848 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:40856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:40860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40862 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:42987 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:42987 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56998 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:54914 - "GET /orders/ac23fc7500854885a6348230fed40bb9 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54530 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57008 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57016 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:61819 - "GET /orders/269ab6980dd043d48af37d36a1059ac0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54818 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58582 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58582 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58582 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:31687 - "GET /orders/b372ba5f74264cb3a411974753fe8c86 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58582 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 0.431,
      "body": {
        "order_id": "f5d3ea85ec8342f08f62eb62352045d1",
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
order-1  | INFO:     127.0.0.1:57034 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58020 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58022 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58032 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58036 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58040 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37428 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37434 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:51112 - "GET /orders/a7d183d0bde042298f75b75805d17903 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25158 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"ae5348f2bfcc4b31ab72e96dedc89bec","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"ebc5e9bce6294e54b1baffa306ed9d45","status":"PENDING","charge_id":null}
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
      "elapsed_s": 0.343,
      "body": {
        "order_id": "ae5348f2bfcc4b31ab72e96dedc89bec",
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
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54034 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56110 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56114 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56122 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41718 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41722 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35842 - "GET /orders/ebc5e9bce6294e54b1baffa306ed9d45 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:52032 - "POST /admin/reset HTTP/1.1" 200 OK
```

