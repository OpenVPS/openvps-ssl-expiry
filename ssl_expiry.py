#!/usr/bin/env python3
"""openvps-ssl-expiry: check TLS certificate expiry for domains. Pure Python 3.

Usage: python3 ssl_expiry.py [--warn DAYS] host[:port] [host[:port] ...]
Exit code 1 if any certificate expires within --warn days (default 14),
is expired, or cannot be checked.
"""
import argparse
import socket
import ssl
import sys
from datetime import datetime, timezone


def days_left(host, port, timeout=8):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=timeout) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as tls:
            cert = tls.getpeercert()
    expires = datetime.fromtimestamp(ssl.cert_time_to_seconds(cert["notAfter"]), tz=timezone.utc)
    return (expires - datetime.now(timezone.utc)).days, expires


def main():
    ap = argparse.ArgumentParser(description="Check TLS certificate expiry")
    ap.add_argument("targets", nargs="+", help="host or host:port")
    ap.add_argument("--warn", type=int, default=14, help="warn if fewer days remain")
    args = ap.parse_args()
    bad = 0
    for t in args.targets:
        host, _, port = t.partition(":")
        try:
            left, exp = days_left(host, int(port or 443))
            status = "OK  " if left >= args.warn else "WARN"
            if left < args.warn:
                bad += 1
            print("%s %s expires %s (%d days)" % (status, t, exp.strftime("%Y-%m-%d"), left))
        except Exception as e:
            bad += 1
            print("FAIL %s %s" % (t, type(e).__name__))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
