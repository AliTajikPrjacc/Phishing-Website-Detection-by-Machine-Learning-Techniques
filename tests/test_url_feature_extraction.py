"""Offline unit tests for the pure feature functions in URLFeatureExtraction.py.

These tests pin the *current* feature behaviour (1 = phishing-leaning,
0 = legitimate-leaning, as in the training data) so a future refactor
cannot silently change the meaning of a feature the saved XGBoost model
(86.4% held-out accuracy) was trained on. No network access is needed:
domain/HTML features are exercised with small fake objects, and the
optional third-party imports of the module (beautifulsoup4, requests)
are stubbed if they are not installed.

Run from the repository root:
    python -m unittest discover -s tests -v
"""

import sys
import types
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# URLFeatureExtraction imports bs4/requests at module level for its
# network features; stub them so these offline tests need no installs.
for _name in ("bs4", "requests"):
    try:
        __import__(_name)
    except ImportError:
        _stub = types.ModuleType(_name)
        if _name == "bs4":
            _stub.BeautifulSoup = object
        sys.modules[_name] = _stub

import URLFeatureExtraction as fe  # noqa: E402


class TestAddressBarFeatures(unittest.TestCase):
    def test_having_ip(self):
        self.assertEqual(fe.havingIP("192.168.1.1"), 1)
        self.assertEqual(fe.havingIP("https://example.com/login"), 0)

    def test_have_at_sign(self):
        self.assertEqual(fe.haveAtSign("https://example.com@evil.test/"), 1)
        self.assertEqual(fe.haveAtSign("https://example.com/login"), 0)

    def test_url_length_threshold_is_54(self):
        self.assertEqual(fe.getLength("https://example.com/" + "a" * 33), 0)  # 53
        self.assertEqual(fe.getLength("https://example.com/" + "a" * 34), 1)  # 54

    def test_url_depth_counts_path_segments(self):
        self.assertEqual(fe.getDepth("https://example.com/"), 0)
        self.assertEqual(fe.getDepth("https://example.com/a/b/c"), 3)

    def test_redirection_only_flags_double_slash_in_path(self):
        self.assertEqual(fe.redirection("http://example.com/login"), 0)
        self.assertEqual(fe.redirection("https://example.com/login"), 0)
        self.assertEqual(fe.redirection("https://example.com//evil.test"), 1)

    def test_https_token_in_domain(self):
        self.assertEqual(fe.httpDomain("https://https-example.com/"), 1)
        self.assertEqual(fe.httpDomain("https://example.com/"), 0)

    def test_shortening_service(self):
        self.assertEqual(fe.tinyURL("https://bit.ly/3abcXYZ"), 1)
        self.assertEqual(fe.tinyURL("https://example.com/login"), 0)

    def test_prefix_suffix_hyphen_in_domain(self):
        self.assertEqual(fe.prefixSuffix("https://secure-login.example.com/"), 1)
        self.assertEqual(fe.prefixSuffix("https://example.com/login"), 0)


class TestDomainFeatures(unittest.TestCase):
    def test_domain_age(self):
        long_lived = SimpleNamespace(
            creation_date=datetime(2020, 1, 1),
            expiration_date=datetime(2030, 1, 1),
        )
        short_lived = SimpleNamespace(
            creation_date=datetime(2026, 1, 1),
            expiration_date=datetime(2026, 3, 1),
        )
        self.assertEqual(fe.domainAge(long_lived), 0)
        self.assertEqual(fe.domainAge(short_lived), 1)
        self.assertEqual(
            fe.domainAge(SimpleNamespace(creation_date=None, expiration_date=None)),
            1,
        )

    def test_domain_end(self):
        soon = SimpleNamespace(
            expiration_date=datetime.now() + timedelta(days=30)
        )
        far = SimpleNamespace(
            expiration_date=datetime.now() + timedelta(days=730)
        )
        # Current coding: <6 months remaining -> 0, otherwise -> 1.
        self.assertEqual(fe.domainEnd(soon), 0)
        self.assertEqual(fe.domainEnd(far), 1)
        self.assertEqual(fe.domainEnd(SimpleNamespace(expiration_date=None)), 1)


class TestHtmlFeatures(unittest.TestCase):
    def test_empty_response_is_phishing_leaning(self):
        self.assertEqual(fe.iframe(""), 1)
        self.assertEqual(fe.mouseOver(""), 1)
        self.assertEqual(fe.rightClick(""), 1)
        self.assertEqual(fe.forwarding(""), 1)

    def test_mouse_over_status_bar_script(self):
        page = SimpleNamespace(
            text="<script>window.onmouseover = hideStatus;</script>"
        )
        clean = SimpleNamespace(text="<html><body>Welcome</body></html>")
        self.assertEqual(fe.mouseOver(page), 1)
        self.assertEqual(fe.mouseOver(clean), 0)

    def test_right_click_disabled(self):
        page = SimpleNamespace(text="if (event.button==2) return false;")
        clean = SimpleNamespace(text="<html><body>Welcome</body></html>")
        # Current coding: right-click handler found -> 0, absent -> 1.
        self.assertEqual(fe.rightClick(page), 0)
        self.assertEqual(fe.rightClick(clean), 1)

    def test_forwarding_history_length(self):
        self.assertEqual(fe.forwarding(SimpleNamespace(history=[object()])), 0)
        self.assertEqual(
            fe.forwarding(SimpleNamespace(history=[object()] * 4)), 1
        )


if __name__ == "__main__":
    unittest.main()
