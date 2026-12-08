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
      "elapsed_s": 2.513,
      "body": {
        "order_id": "381e79159076437eb64ac2bf125e72be",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34342 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34348 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58185 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34380 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51994 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:52006 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52016 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:52018 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59204 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59212 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59222 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59244 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25711 - "GET /orders/be789a8e59e9477c8b45487dadd8673b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"2ea70636fd6f4be08b1fd54780ea821a","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"b841425aa079406b91ff4245c1abfbcf","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.507,
      "body": {
        "order_id": "2ea70636fd6f4be08b1fd54780ea821a",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34348 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58185 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34380 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51994 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:52006 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52016 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:52018 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59204 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59212 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59222 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59244 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25711 - "GET /orders/be789a8e59e9477c8b45487dadd8673b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28047 - "GET /orders/b841425aa079406b91ff4245c1abfbcf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"0569702be9954c98bf6a98d9aac2763d","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"8cc99e5fdc5c4adb9e35885870af7275","status":"PENDING","charge_id":null}
assert 202 == 503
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
        "order_id": "0569702be9954c98bf6a98d9aac2763d",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34364 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58185 - "GET /orders/694094c7b8f04438a9700f3d724d1353 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34380 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:51988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:51994 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:52006 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:52016 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:52018 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:59204 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59212 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59222 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59244 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25711 - "GET /orders/be789a8e59e9477c8b45487dadd8673b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28047 - "GET /orders/b841425aa079406b91ff4245c1abfbcf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54334 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27019 - "GET /orders/8cc99e5fdc5c4adb9e35885870af7275 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.505,
      "body": {
        "order_id": "77c59ee6b01d4b7d97f4c451f7830220",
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
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:59228 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28762 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59244 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25711 - "GET /orders/be789a8e59e9477c8b45487dadd8673b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:33410 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28047 - "GET /orders/b841425aa079406b91ff4245c1abfbcf HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:21363 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54328 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54334 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:27019 - "GET /orders/8cc99e5fdc5c4adb9e35885870af7275 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54820 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59000 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59004 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59018 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59030 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:59036 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49672 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:36780 - "GET /orders/ca93162acda140d4b71d59acbe7b73b0 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:58098 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"694094c7b8f04438a9700f3d724d1353","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"ddabd404865b4d8e84763b43ca4aaaf1","status":"PENDING","charge_id":null}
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
      "elapsed_s": 2.519,
      "body": {
        "order_id": "694094c7b8f04438a9700f3d724d1353",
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
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57100 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52452 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52462 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52478 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52488 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52496 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54338 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54352 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25808 - "GET /orders/ddabd404865b4d8e84763b43ca4aaaf1 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19795 - "POST /admin/reset HTTP/1.1" 200 OK
```

