# Nagad FastAPI SDK

Unofficial server-side client for Nagad hosted checkout. It connects to a payment bridge you run with Node.js and Redis. The bridge uses the existing Nagad server SDK for gateway authentication and payment verification. Run your own bridge with [the setup guide](https://nagad-sdk.tashanto.com/docs/integrations/).

## Install

```sh
pip install "git+https://github.com/iamtashanto/nagad-python.git@v0.1.0"
pip install "git+https://github.com/iamtashanto/nagad-fastapi.git@v0.1.0"
```

## Connect

Set `NAGAD_BRIDGE_URL` to the bridge origin or reverse-proxy prefix and `NAGAD_BRIDGE_TOKEN` to the bridge's bearer credential. Both belong in server-side configuration.

Annotate a synchronous checkout endpoint's dependency with `PaymentClient`.

```python
from nagad_fastapi import PaymentClient

def start_checkout(client: PaymentClient):
    # Use an order and amount obtained from your backend database.
    return client.create("ORDER001", "125.00")
```

Add the dependency to your own router after authenticating the
customer and loading the order. Persist the payment reference before
redirecting. The underlying Python client is synchronous. Use a
synchronous route or a worker thread if your router is asynchronous.

## Verify and fulfill

Create checkout from an authenticated merchant order with an amount stored in your database. Pass a BDT decimal string such as `"125.00"`. Save the payment reference returned by create against that order before redirecting. Treat the browser callback as a signal, look up the saved reference, and verify server-to-server. Fulfill only when the verified result has `paid: true` and its reference, order identifier, BDT amount and currency match your record. Use a database transaction or an outbox to make fulfillment idempotent.

A failed request can have an unknown outcome. Avoid retrying create automatically. The bridge's reconcile operation checks a previously saved payment reference. Merchant sandbox and live availability are documented in the [feature status](https://nagad-sdk.tashanto.com/docs/status/).

## License

MIT. Community project maintained by [TA Shanto](https://github.com/iamtashanto).
