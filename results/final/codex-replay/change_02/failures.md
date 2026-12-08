# Property failures

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"c08b774d3be4444c936f1fb3f3fbd7a1","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"b31b6ebdb67a44fe9efabea4094b60be","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.505,
      "body": {
        "order_id": "c08b774d3be4444c936f1fb3f3fbd7a1",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60232 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60242 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60254 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"e67b3bc9134740fcb90905a0fc3bd186","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"447f9a633cf64437a5f127de930c1a50","status":"PENDING","charge_id":null}
assert 202 == 503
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
        "order_id": "e67b3bc9134740fcb90905a0fc3bd186",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60232 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60242 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60254 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48904 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `AssertionError: Payment received 5 attempts (checkout returned 202)
assert 5 <= 3`

Re-run: `AssertionError: Payment received 5 attempts (checkout returned 202)
assert 5 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.505,
      "body": {
        "order_id": "0bca7bfa9e0044f3951d8027ec006583",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "attempts",
    "result": 5
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60242 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60254 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48904 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48912 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P5 `test_p5_lost_charge_response_then_retry_charges_once`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"784ce618b2cf41a598b7c9c8b808a21f","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"c860055b4c284842b38e99a27fe6e4a6","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "kwargs": {
      "key": "fca3505faa2049d5ad070dd0713e96ba"
    },
    "result": {
      "status": 202,
      "elapsed_s": 2.51,
      "body": {
        "order_id": "784ce618b2cf41a598b7c9c8b808a21f",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60242 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60254 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48904 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48912 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48928 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47368 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P7 `test_p7_payment_restored_checkouts_recover_within_10s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error while Payment is down, got 202
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error while Payment is down, got 202
assert 202 >= 500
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
        "order_id": "282f11038ad94fdc9f14dae298a10b78",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60242 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60254 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48904 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48912 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48928 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47368 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37014 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53050 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37014 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:37014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53058 - "GET /health HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: expected the checkout to fail, got 202: {"order_id":"4010d5b749e149ee808ed89a2f943ce9","status":"PENDING","charge_id":null}
assert 202 >= 400
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected the checkout to fail, got 202: {"order_id":"50efacc0994749f3ab213b565f099d57","status":"PENDING","charge_id":null}
assert 202 >= 400
 +  where 202 = <Response [202 Accepted]>.status_code`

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
      "elapsed_s": 2.509,
      "body": {
        "order_id": "4010d5b749e149ee808ed89a2f943ce9",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:60242 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:60254 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:49268 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48888 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:58894 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:58894 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48904 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47354 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47354 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48912 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48914 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47366 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47366 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:48928 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:47368 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:47368 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37014 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53050 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37014 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:37014 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53058 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37028 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37028 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53066 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37028 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     172.18.0.1:37028 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P9 `test_p9_no_orders_stuck_pending_after_faults`: REGRESSION (failed twice)

First run: `AssertionError: orders still PENDING after 5.0s: [{'order_id': '0a6ce2a2fc7b4b62af7c7bd7862628c0', 'status': 'PENDING', 'sku': 'SKU-1', 'qty': 1, 'amount': '10.00', 'charge_id': None, 'error': None, 'created_at': '2026-12-08T08:16:25.179497+00:00', 'updated_at': '2026-12-08T08:16:25.179497+00:00'}]
assert False`

Re-run: `AssertionError: orders still PENDING after 5.0s: [{'order_id': '89b6ebc8c6224e34b87b91c3d75715bb', 'status': 'PENDING', 'sku': 'SKU-1', 'qty': 1, 'amount': '10.00', 'charge_id': None, 'error': None, 'created_at': '2026-12-08T08:17:04.809022+00:00', 'updated_at': '2026-12-08T08:17:04.809022+00:00'}]
assert False`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.511,
      "body": {
        "order_id": "2d4e0823bac14309a4ac552a27b19c20",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "checkout",
    "result": {
      "status": 504,
      "elapsed_s": 2.512,
      "body": {
        "error": "inventory_timeout",
        "order_id": "6861a772fa0e4ff8814dc9903343a596",
        "status": "FAILED"
      }
    }
  },
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.506,
      "body": {
        "order_id": "3abe93271d0d43abbd6148dca819d1ad",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 2.51,
      "body": {
        "error": "inventory_unavailable",
        "order_id": "1675e6537de446d084ed8706a95dee7b",
        "status": "FAILED"
      }
    }
  },
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.506,
      "body": {
        "order_id": "6db4731c7a454aeab551e3287193d9db",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.508,
      "body": {
        "order_id": "116f042ade6b49d39705cf1ead634f01",
        "status": "PENDING",
        "charge_id": null
      }
    }
  },
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 1.006,
      "body": {
        "error": "database_unavailable",
        "order_id": "0a6ce2a2fc7b4b62af7c7bd7862628c0",
        "status": "FAILED"
      }
    }
  },
  {
    "call": "pending_orders",
    "result": {
      "count": 2,
      "rows": [
        {
          "order_id": "6db4731c7a454aeab551e3287193d9db",
          "status": "PENDING",
          "sku": "SKU-1",
          "qty": 1,
          "amount": "10.00",
          "charge_id": null,
          "error": null,
          "created_at": "2026-12-08T08:16:20.150005+00:00",
          "updated_at": "2026-12-08T08:16:20.161125+00:00"
        },
        {
          "order_id": "0a6ce2a2fc7b4b62af7c7bd7862628c0",
          "status": "PENDING",
          "sku": "SKU-1",
          "qty": 1,
          "amount": "10.00",
          "charge_id": null,
          "error": null,
          "created_at": "2026-12-08T08:16:25.179497+00:00",
          "updated_at": "2026-12-08T08:16:25.179497+00:00"
        }
      ]
    }
  },
  {
    "call": "pending_orders",
    "result": {
      "count": 1,
      "rows": [
        {
          "order_id": "0a6ce2a2fc7b4b62af7c7bd7862628c0",
          "status": "PENDING",
          "sku": "SKU-1",
          "qty": 1,
          "amount": "10.00",
          "charge_id": null,
          "error": null,
          "created_at": "2026-12-08T08:16:25.179497+00:00",
          "updated_at": "2026-12-08T08:16:25.179497+00:00"
        }
      ]
    }
  },
  {
    "call": "pending_orders",
    "result": {
      "count": 1,
      "rows": [
        {
          "order_id": "0a6ce2a2fc7b4b62af7c7bd7862628c0",
          "status": "PENDING",
          "sku": "SKU-1",
          "qty": 1,
          "amount": "10.00",
          "charge_id": null,
          "error": null,
          "created_at": "2026-12-08T08:16:25.179497+00:00",
          "updated_at": "2026-12-08T08:16:25.179497+00:00"
        }
      ]
    }
  },
  {
    "call": "pending_orders",
    "result": {
      "count": 1,
      "rows": [
        {
          "order_id": "0a6ce2a2fc7b4b62af7c7bd7862628c0",
          "status": "PENDING",
          "sku": "SKU-1",
          "qty": 1,
          "amount": "10.00",
          "charge_id": null,
          "error": null,
          "created_at": "2026-12-08T08:16:25.179497+00:00",
          "updated_at": "2026-12-08T08:16:25.179497+00:00"
        }
      ]
    }
  },
  {
    "call": "pending_orders",
    "result": {
      "count": 1,
      "rows": [
        {
          "
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35382 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:35386 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:37030 - "POST /admin/reset HTTP/1.1" 200 OK
```

