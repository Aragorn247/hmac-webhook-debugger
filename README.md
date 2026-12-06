# HMAC Webhook Debugger

Lightweight, zero-dependency Python CLI to send signed (`X-Hub-Signature-256`) or intentionally corrupted HMAC-SHA256 webhook payloads to your local endpoints.

Built with Python's standard library only—no `pip install`, no external packages, no cloud accounts.

## Quick Start

1. Send a valid signed test webhook (default event: `payment.succeeded`):

```bash
python webhook_ping.py --url http://127.0.0.1:8000/webhook --secret my_test_secret
```

2. Send a corrupted signature (`--corrupt-sig`) to test if your server rejects invalid signatures:

```bash
python webhook_ping.py --url http://127.0.0.1:8000/webhook --secret my_test_secret --corrupt-sig
```

3. Send a custom event name (`--event`):

```bash
python webhook_ping.py --url http://127.0.0.1:8000/webhook --secret my_test_secret --event invoice.paid
```

4. Set a custom timeout in seconds (`--timeout`):

```bash
python webhook_ping.py --url http://127.0.0.1:8000/webhook --secret my_test_secret --timeout 10
```

## CLI Options

* `--url`: Target webhook URL (default: `[http://127.0.0.1:8000/webhook](http://127.0.0.1:8000/webhook)`)
* `--secret`: Shared secret used to compute the `HMAC-SHA256` signature (required)
* `--event`: Event name included in the JSON payload (default: `payment.succeeded`)
* `--corrupt-sig`: Alters the signature tail to verify your handler's rejection logic
* `--timeout`: Request timeout in seconds (default: `5.0`)

## Need Full Local Capture, Fault Simulation & Unittest Export?

If you want a full local web dashboard to capture live HTTP requests, edit JSON payloads on the fly, simulate duplicate bursts, malformed JSON, or delayed deliveries, and export standalone Python `unittest` scripts with one click, check out **Webhook & API Replay Studio**:

👉 [Webhook & API Replay Studio on Gumroad](https://aragorndev.gumroad.com/l/webhook-replay-studio)

## License

MIT License.