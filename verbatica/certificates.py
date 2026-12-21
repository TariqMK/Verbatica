"""How the app checks HTTPS certificates: with the operating system's own verifier, as a browser does.

Python's own check misses root certificates that Windows hasn't downloaded yet, and a built macOS app
may have no certificate file at all. Pass ssl_context() to every HTTPS request."""

from __future__ import annotations

import ssl

import truststore


def ssl_context() -> ssl.SSLContext:
    """A context that checks the certificate and the host name with the operating system's verifier."""
    return truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)


def is_certificate_error(error: BaseException) -> bool:
    """True when a request failed on the certificate check. urllib wraps that error in a URLError."""
    return isinstance(getattr(error, "reason", error), ssl.SSLCertVerificationError)


def certificate_message(site: str) -> str:
    """What to tell the user. The internet connection works, so it isn't blamed."""
    return (f"Can't check {site}'s security certificate. Check the computer's date and time, "
            "and any antivirus or VPN that inspects web traffic.")
