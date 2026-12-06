import argparse
import hashlib
import hmac
import json
import sys
import urllib.error
import urllib.request


def sign_payload(secret: str, raw_body: bytes) -> str:
    digest = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    return f"sha256={digest}"


def send_webhook(
    url: str,
    secret: str,
    event_name: str,
    corrupt_sig: bool,
    timeout: float,
) -> int:
    payload = {
        "event": event_name,
        "test_mode": True,
        "data": {
            "id": "evt_demo_001",
            "status": "succeeded",
        },
    }
    raw_body = json.dumps(payload, separators=(",", ":")).encode("utf-8")

    signature = sign_payload(secret, raw_body)
    if corrupt_sig:
        signature = signature[:-4] + ("0000" if signature[-4:] != "0000" else "ffff")

    headers = {
        "Content-Type": "application/json",
        "X-Hub-Signature-256": signature,
        "User-Agent": "hmac-webhook-debugger/0.1.0",
    }

    req = urllib.request.Request(url=url, data=raw_body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            print(f"HTTP {resp.status} | Signature sent: {signature[:18]}...")
            if body:
                print(f"Response: {body[:300]}")
            return 0
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code} ({exc.reason}) | Signature sent: {signature[:18]}...")
        if err_body:
            print(f"Response: {err_body[:300]}")
        return 0
    except urllib.error.URLError as exc:
        print(f"Connection error: {exc.reason}", file=sys.stderr)
        return 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Send signed or corrupt HMAC-SHA256 test webhooks."
    )
    parser.add_argument(
        "--url",
        default="http://127.0.0.1:8000/webhook",
        help="Target webhook URL",
    )
    parser.add_argument(
        "--secret",
        required=True,
        help="HMAC-SHA256 shared secret",
    )
    parser.add_argument(
        "--event",
        default="payment.succeeded",
        help="Event name inside JSON payload",
    )
    parser.add_argument(
        "--corrupt-sig",
        action="store_true",
        help="Send an intentionally invalid signature",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds",
    )
    args = parser.parse_args()

    return send_webhook(
        url=args.url,
        secret=args.secret,
        event_name=args.event,
        corrupt_sig=args.corrupt_sig,
        timeout=args.timeout,
    )


if __name__ == "__main__":
    raise SystemExit(main())