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
      "elapsed_s": 2.563,
      "body": {
        "order_id": "4d92603b05b0459297e5fcd8c058069b",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:34156 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35306 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23789 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43440 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:39644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59956 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39674 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33232 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:33258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29377 - "GET /orders/cf688647a85c4ab7a5234398438d9962 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30035 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"f9549b363a794997b905e8dca87ae3de","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"868c0dfbfb87400ba936bc2d1908231e","status":"PENDING","charge_id":null}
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
        "order_id": "f9549b363a794997b905e8dca87ae3de",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35306 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23789 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43440 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:39644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59956 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39674 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33232 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:33258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29377 - "GET /orders/cf688647a85c4ab7a5234398438d9962 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30035 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57696 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57712 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57724 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:46286 - "GET /orders/868c0dfbfb87400ba936bc2d1908231e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54984 - "GET /health HTTP/1.1" 200 OK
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
      "elapsed_s": 2.594,
      "body": {
        "order_id": "ba9f36189a8847659fa7ee83f8d9e5d5",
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
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39674 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33232 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:33258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29377 - "GET /orders/cf688647a85c4ab7a5234398438d9962 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30035 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57696 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57712 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57724 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:46286 - "GET /orders/868c0dfbfb87400ba936bc2d1908231e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54984 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55000 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55012 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56938 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19950 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"79d36fc7ddc5474e892b6c0665a1068b","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"b026e0e5c26148e6a479e451b3761e0f","status":"PENDING","charge_id":null}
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
        "order_id": "79d36fc7ddc5474e892b6c0665a1068b",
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
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35256 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36422 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36432 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36446 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36460 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36464 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43620 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:34680 - "GET /orders/b026e0e5c26148e6a479e451b3761e0f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18145 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: flaky (failed, then passed on re-run; not a regression)

First run: `AssertionError: expected an error, got 202: {"order_id":"41e751212bc941b3b2c854468178940e","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: passed

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.522,
      "body": {
        "order_id": "41e751212bc941b3b2c854468178940e",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35306 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35312 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35324 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:23789 - "GET /orders/79d36fc7ddc5474e892b6c0665a1068b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:43426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43440 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:43442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:39644 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39658 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:59956 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39662 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59956 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39674 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:39678 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33232 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33248 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:61111 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:33258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29377 - "GET /orders/cf688647a85c4ab7a5234398438d9962 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30035 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57696 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57712 - "GET /health HTTP/1.1" 200 OK
```

## P5 `test_p5_lost_charge_response_then_retry_charges_once`: flaky (failed, then passed on re-run; not a regression)

First run: `AssertionError: no order_id in response: {"error":"checkout_rate_limiter_unavailable"}
assert None`

Re-run: passed

Measured (first run):

```json
[
  {
    "call": "checkout",
    "kwargs": {
      "key": "951c26502883482a82c181a253f770d5"
    },
    "result": {
      "status": 503,
      "elapsed_s": 0.297,
      "body": {
        "error": "checkout_rate_limiter_unavailable"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:33258 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40600 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:40602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37546 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37550 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37564 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:29377 - "GET /orders/cf688647a85c4ab7a5234398438d9962 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37568 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30035 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57696 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43914 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:43914 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57712 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57724 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57726 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:46286 - "GET /orders/868c0dfbfb87400ba936bc2d1908231e HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:20838 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54984 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54988 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55000 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55012 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56930 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56938 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:19950 - "GET /orders/9d1702a815964338be59e76ab25f2d30 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:28654 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56950 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47589 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47589 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36166 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47589 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36176 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47589 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:47589 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36182 - "GET /health HTTP/1.1" 200 OK
```

