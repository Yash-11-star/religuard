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
      "elapsed_s": 2.515,
      "body": {
        "order_id": "0c25e9b632f0474d897e3f27e7c9c212",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:50856 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46294 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46296 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46310 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46379 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46316 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:37806 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37820 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37830 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54278 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54284 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38747 - "GET /orders/e2b5304cdc944873ab4af84fb2e46a86 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"39870b33332241c7b40f2b837e0be32f","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"48b681acb17e444bb1da7d7fb7850976","status":"PENDING","charge_id":null}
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
        "order_id": "39870b33332241c7b40f2b837e0be32f",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46294 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46296 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46310 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46379 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46316 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:37806 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37820 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37830 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54278 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54284 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38747 - "GET /orders/e2b5304cdc944873ab4af84fb2e46a86 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54310 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:63542 - "GET /orders/48b681acb17e444bb1da7d7fb7850976 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"6129bb53217b4bd29ec0adfdf2b20185","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"db87a0a3c9134ddd9f23e306437f6b9f","status":"PENDING","charge_id":null}
assert 202 == 503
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
        "order_id": "6129bb53217b4bd29ec0adfdf2b20185",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46296 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46310 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:46379 - "GET /orders/c65bec6c5b9f4cb58445893379d7193f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46316 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37794 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     127.0.0.1:37806 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37820 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:37830 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54278 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54284 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38747 - "GET /orders/e2b5304cdc944873ab4af84fb2e46a86 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54310 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:63542 - "GET /orders/48b681acb17e444bb1da7d7fb7850976 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33604 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33612 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:22130 - "GET /orders/db87a0a3c9134ddd9f23e306437f6b9f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "POST /admin/reset HTTP/1.1" 200 OK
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
      "elapsed_s": 2.516,
      "body": {
        "order_id": "6cde21cfe5774efba391ceeba317fe59",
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
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:54278 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:53959 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54284 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:54298 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:38747 - "GET /orders/e2b5304cdc944873ab4af84fb2e46a86 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:41413 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:54310 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:63542 - "GET /orders/48b681acb17e444bb1da7d7fb7850976 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:22923 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33604 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33612 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:22130 - "GET /orders/db87a0a3c9134ddd9f23e306437f6b9f HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:57991 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33626 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33640 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:33654 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49040 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49046 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49052 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49056 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:27240 - "GET /orders/9c647a272e974bbd86143eb5fb816255 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:18601 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"c65bec6c5b9f4cb58445893379d7193f","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"7126d08ace0949ed9abe307bb6539fe5","status":"PENDING","charge_id":null}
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
        "order_id": "c65bec6c5b9f4cb58445893379d7193f",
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
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44722 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44734 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44746 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52910 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52916 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52918 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52932 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:52936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:30764 - "GET /orders/7126d08ace0949ed9abe307bb6539fe5 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35844 - "POST /admin/reset HTTP/1.1" 200 OK
```

