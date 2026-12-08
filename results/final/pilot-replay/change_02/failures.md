# Property failures

## P1 `test_p1_slow_payment_gives_error_within_3s`: REGRESSION (failed twice)

First run: `AssertionError: answered in 20.03s
assert 20.026757500017993 <= 3.0`

Re-run: `AssertionError: answered in 18.45s
assert 18.449876166996546 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 504,
      "elapsed_s": 20.027,
      "body": {
        "error": "payment_timeout",
        "order_id": "f1d29bb4ac0042ce969bcdb6c058d05a",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     127.0.0.1:58728 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:58730 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56152 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56156 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56158 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56164 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:56180 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60960 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60972 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60984 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52846 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60990 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:32768 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44402 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44436 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44784 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:54072 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P3 `test_p3_payment_down_gives_clean_503`: REGRESSION (failed twice)

First run: `AssertionError: answered in 19.25s
assert 19.248163625015877 <= 3.0`

Re-run: `AssertionError: answered in 18.52s
assert 18.51582958304789 <= 3.0`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 503,
      "elapsed_s": 19.248,
      "body": {
        "error": "payment_unavailable",
        "order_id": "9aa61f6164e842e5b2f6fa991e0ec743",
        "status": "FAILED"
      }
    }
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60984 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52846 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60990 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:32768 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44402 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44436 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44784 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:54072 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52628 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44802 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44818 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49590 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55188 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55200 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52628 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52628 - "POST /admin/reset HTTP/1.1" 200 OK
```

## P4 `test_p4_payment_503_burst_bounded_retries`: REGRESSION (failed twice)

First run: `AssertionError: Payment received 11 attempts (checkout returned 200)
assert 11 <= 3`

Re-run: `AssertionError: Payment received 11 attempts (checkout returned 200)
assert 11 <= 3`

Measured (first run):

```json
[
  {
    "call": "checkout",
    "result": {
      "status": 200,
      "elapsed_s": 12.161,
      "body": {
        "order_id": "59d16b30150b4e0a9e37ddc32e8d69d2",
        "status": "CONFIRMED",
        "charge_id": 1
      }
    }
  },
  {
    "call": "attempts",
    "result": 11
  }
]
```

Order service log, last 50 lines after the re-run:

```
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "GET /admin/orders?status=PENDING HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60984 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52846 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52846 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:60990 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:32768 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44402 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44406 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44410 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44426 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44436 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44780 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44784 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:54072 - "POST /checkout HTTP/1.1" 504 Gateway Timeout
order-1  | INFO:     172.18.0.1:54072 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52628 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52628 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44796 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44802 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:44818 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49590 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49602 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49606 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49622 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:49636 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55188 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55200 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52628 - "POST /checkout HTTP/1.1" 503 Service Unavailable
order-1  | INFO:     172.18.0.1:52628 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52128 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52128 - "POST /admin/reset HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55214 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55216 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55220 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55088 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55090 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     127.0.0.1:55098 - "GET /health HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52128 - "POST /checkout HTTP/1.1" 200 OK
order-1  | INFO:     172.18.0.1:52128 - "POST /admin/reset HTTP/1.1" 200 OK
```

