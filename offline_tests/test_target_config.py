"""Target configuration tests: no Selenium, browser or external requests."""
import unittest

from config.config import resolve_base_url


class TargetConfigTests(unittest.TestCase):
    def test_default_target(self):
        self.assertEqual(resolve_base_url({}), "http://127.0.0.1:3000/")

    def test_loopback_targets_are_allowed(self):
        for url in ("http://localhost:3000", "https://127.0.0.2:8443/demo", "http://[::1]:3000/"):
            with self.subTest(url=url):
                self.assertEqual(resolve_base_url({"JUICE_SHOP_BASE_URL": url}), url.rstrip("/") + "/")

    def test_remote_requires_explicit_opt_in(self):
        for url in ("https://qa.example.com/", "http://192.0.2.1:3000/", "https://localhost.example.com/"):
            with self.subTest(url=url):
                with self.assertRaisesRegex(ValueError, "non-loopback"):
                    resolve_base_url({"JUICE_SHOP_BASE_URL": url})
                self.assertEqual(resolve_base_url({
                    "JUICE_SHOP_BASE_URL": url,
                    "JUICE_SHOP_ALLOW_EXTERNAL_TARGET": "true",
                }), url)

    def test_invalid_url_rejected_even_with_opt_in(self):
        urls = ("", "localhost:3000", "file:///tmp", "http://", "http://localhost:99999",
                "https://user:pass@example.com", "http://localhost/#/register", "http://localhost/?x=1",
                "http://localhost/a b", "http://localhost\\example.com")
        for url in urls:
            with self.subTest(url=url), self.assertRaises(ValueError):
                resolve_base_url({"JUICE_SHOP_BASE_URL": url, "JUICE_SHOP_ALLOW_EXTERNAL_TARGET": "true"})

    def test_invalid_external_opt_in(self):
        for value in ("yes", "1", "", "tru"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                resolve_base_url({"JUICE_SHOP_ALLOW_EXTERNAL_TARGET": value})
