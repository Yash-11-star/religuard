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
      "elapsed_s": 2.508,
      "body": {
        "order_id": "bf24701c2d544e4781a99343701fa5fa",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:54216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54230 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54236 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19015 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46340 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:46364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46378 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60518 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60524 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60536 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44876 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44878 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62092 - "GET /orders/8877fc92f86b4e768a9b1a581769be9b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"93f99632dac240ed836b04a511a9efbd","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"b53ae321cd9a4401a1c163a2c6ff2c12","status":"PENDING","charge_id":null}
assert 202 >= 500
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
        "order_id": "93f99632dac240ed836b04a511a9efbd",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54230 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54236 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19015 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46340 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:46364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46378 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60518 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60524 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60536 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44876 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44878 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62092 - "GET /orders/8877fc92f86b4e768a9b1a581769be9b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53191 - "GET /orders/b53ae321cd9a4401a1c163a2c6ff2c12 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44890 - "GET /health HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"8e666ef5d30a46be8345ffdac22ab7b9","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"6a037cae517b4297b4d7a54b8a91cde6","status":"PENDING","charge_id":null}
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
        "order_id": "8e666ef5d30a46be8345ffdac22ab7b9",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54236 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19015 - "GET /orders/843d973bc653477590d02963e5ed2424 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46340 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:46364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:46378 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60518 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60522 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60524 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60536 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44876 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44878 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62092 - "GET /orders/8877fc92f86b4e768a9b1a581769be9b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53191 - "GET /orders/b53ae321cd9a4401a1c163a2c6ff2c12 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44890 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54792 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:17781 - "GET /orders/6a037cae517b4297b4d7a54b8a91cde6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.511,
      "body": {
        "order_id": "c4581fade7a5432eb7dd208a5e93f455",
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
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44860 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:33856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33856 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44876 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44878 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:62092 - "GET /orders/8877fc92f86b4e768a9b1a581769be9b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34980 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53191 - "GET /orders/b53ae321cd9a4401a1c163a2c6ff2c12 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27797 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44890 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54792 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:17781 - "GET /orders/6a037cae517b4297b4d7a54b8a91cde6 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39084 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54804 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54808 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54824 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54826 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38950 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38966 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39783 - "GET /orders/3e4d0c37c640411b9cd050992edc1b7d HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20162 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"843d973bc653477590d02963e5ed2424","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"9d0f0808e3034701a6aa3351afb70d04","status":"PENDING","charge_id":null}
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
        "order_id": "843d973bc653477590d02963e5ed2424",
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
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37304 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37316 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37320 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49080 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49092 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49102 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47221 - "GET /orders/9d0f0808e3034701a6aa3351afb70d04 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:39028 - "POST /admin/reset HTTP/1.1" 200 OK
```

