# Property failures

## P11 `test_p11_crashed_dependency_fails_fast_then_recovers[payment]`: REGRESSION (failed twice)

First run: `AssertionError: expected an error while payment is dead, got 202
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: answered in 3.27s while payment was dead
assert 3.274439500000881 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.928,
      "body": {
        "order_id": "443056218fe346f1b5d94b2af35d96df",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58042 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58054 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58066 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36892 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35362 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36902 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36916 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38102 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38104 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53408 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35128 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35128 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53412 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60192 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43400 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60224 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57270 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57272 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47012 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25363 - "GET /orders/682ee709b51b427db116102fbf87af8a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59485 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: expected an error, got 202: {"order_id":"377cd5fb49014d53bbce1569097c273b","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: expected an error, got 202: {"order_id":"103e1645a0eb4f2da56d9b481f9cc86b","status":"PENDING","charge_id":null}
assert 202 >= 500
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 2.118,
      "body": {
        "order_id": "377cd5fb49014d53bbce1569097c273b",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58054 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58066 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36892 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35362 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36902 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36916 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38102 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38104 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53408 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35128 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35128 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53412 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60192 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43400 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60224 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57270 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57272 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47012 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25363 - "GET /orders/682ee709b51b427db116102fbf87af8a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59485 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47034 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47050 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60592 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:32725 - "GET /orders/103e1645a0eb4f2da56d9b481f9cc86b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60604 - "GET /health HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: got 202: {"order_id":"3089451602dd4ceb868f7183778eafda","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Re-run: `AssertionError: got 202: {"order_id":"f6298425e28c4e1e8bbcb5148c7de306","status":"PENDING","charge_id":null}
assert 202 == 503
 +  where 202 = <Response [202 Accepted]>.status_code`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.412,
      "body": {
        "order_id": "3089451602dd4ceb868f7183778eafda",
        "status": "PENDING",
        "charge_id": null
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58066 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36892 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35362 - "GET /orders/ac92dd42ebe6480fbd19f36e106affec HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36902 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36916 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:36920 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:36936 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 429 Too Many Requests
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38096 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     127.0.0.1:38102 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26685 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38104 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53408 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35128 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:35128 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53412 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:53420 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60192 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:43400 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     127.0.0.1:60202 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60218 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60224 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57270 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57272 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57274 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47010 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47012 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47024 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:25363 - "GET /orders/682ee709b51b427db116102fbf87af8a HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59485 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47034 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:47050 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60592 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:32725 - "GET /orders/103e1645a0eb4f2da56d9b481f9cc86b HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:59094 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60604 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26049 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26049 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26049 - "POST /checkout HTTP/1.1" 202 Accepted
order-1  | INFO:     192.168.65.1:35279 - "GET /orders/f6298425e28c4e1e8bbcb5148c7de306 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:26049 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60614 - "GET /health HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `AssertionError: Payment received 11 attempts (checkout returned 202)
assert 11 <= 3`

Re-run: `AssertionError: Payment received 10 attempts (checkout returned 202)
assert 10 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 202,
      "elapsed_s": 0.35,
      "body": {
        "order_id": "2c4ec57835664a69b388de399971309e",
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
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:38968 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57814 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57828 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57836 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:57842 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41392 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41418 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:44484 - "GET /orders/954bd41945e146ea98e4e0f7e03e9317 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:60135 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:41428 - "GET /health HTTP/1.1" 200 OK
```

## P8 `test_p8_failed_payment_releases_reservation[payment_down]`: REGRESSION (failed twice)

First run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"ac92dd42ebe6480fbd19f36e106affec","status":"PENDING","charge_id":null}
assert 'PENDING' != 'PENDING'`

Re-run: `AssertionError: order still PENDING 30 s after checkout, holding its reservation: {"order_id":"1e624fbac8fd4c63b05e79c7640b04d7","status":"PENDING","charge_id":null}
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
      "elapsed_s": 0.238,
      "body": {
        "order_id": "ac92dd42ebe6480fbd19f36e106affec",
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
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45484 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:45486 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46436 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46442 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46444 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46454 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:46460 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37704 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37716 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:31641 - "GET /orders/1e624fbac8fd4c63b05e79c7640b04d7 HTTP/1.1" 200 OK
order-1  | INFO:     192.168.65.1:54605 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:37724 - "GET /health HTTP/1.1" 200 OK
```

