"""Tests for type hints verification in fake-useragent package."""
import os
import subprocess
import sys
import unittest


class TestTypeHints(unittest.TestCase):
    """Test cases for verifying type hints are properly added to the package."""

    def test_py_typed_marker_exists(self):
        """Test that py.typed marker file exists, indicating this is a typed package."""
        import fake_useragent
        package_dir = os.path.dirname(fake_useragent.__file__)
        py_typed_path = os.path.join(package_dir, "py.typed")
        self.assertTrue(
            os.path.exists(py_typed_path),
            f"py.typed marker file should exist at {py_typed_path}"
        )

    def test_utils_has_type_annotations(self):
        """Test that utils module has proper type annotations."""
        from fake_useragent import utils
        
        # Check that BrowserUserAgentData TypedDict exists
        self.assertTrue(
            hasattr(utils, "BrowserUserAgentData"),
            "utils module should have BrowserUserAgentData TypedDict"
        )
        
        # Check that load function has return type annotation
        load_annotations = getattr(utils.load, "__annotations__", {})
        self.assertIn(
            "return",
            load_annotations,
            "load() function should have return type annotation"
        )

    def test_browser_user_agent_data_typed_dict(self):
        """Test that BrowserUserAgentData is a proper TypedDict with expected keys."""
        from fake_useragent.utils import BrowserUserAgentData
        from typing import get_type_hints
        
        # Get type hints from the TypedDict
        hints = get_type_hints(BrowserUserAgentData)
        
        # Verify expected keys exist
        expected_keys = ["useragent", "percent", "type", "system", "browser", "version", "os"]
        for key in expected_keys:
            self.assertIn(
                key,
                hints,
                f"BrowserUserAgentData should have '{key}' field"
            )

    def test_fake_user_agent_init_has_type_annotations(self):
        """Test that FakeUserAgent.__init__ has type annotations for parameters."""
        from fake_useragent.fake import FakeUserAgent
        
        init_annotations = getattr(FakeUserAgent.__init__, "__annotations__", {})
        
        # Check that key parameters have type annotations
        expected_params = ["browsers", "os", "min_version", "min_percentage", "platforms", "fallback", "safe_attrs"]
        for param in expected_params:
            self.assertIn(
                param,
                init_annotations,
                f"FakeUserAgent.__init__ should have type annotation for '{param}'"
            )

    def test_fake_user_agent_methods_have_type_annotations(self):
        """Test that FakeUserAgent methods have proper type annotations."""
        from fake_useragent.fake import FakeUserAgent
        
        # Check getBrowser method
        get_browser_annotations = getattr(FakeUserAgent.getBrowser, "__annotations__", {})
        self.assertIn(
            "request",
            get_browser_annotations,
            "getBrowser should have type annotation for 'request' parameter"
        )
        self.assertIn(
            "return",
            get_browser_annotations,
            "getBrowser should have return type annotation"
        )
        
        # Check _filter_useragents method
        filter_annotations = getattr(FakeUserAgent._filter_useragents, "__annotations__", {})
        self.assertIn(
            "return",
            filter_annotations,
            "_filter_useragents should have return type annotation"
        )

    def test_fake_user_agent_properties_have_type_annotations(self):
        """Test that FakeUserAgent properties have return type annotations."""
        from fake_useragent.fake import FakeUserAgent
        
        # Check that property getters have return type annotations
        properties_to_check = ["chrome", "edge", "firefox", "safari", "random"]
        for prop_name in properties_to_check:
            prop = getattr(FakeUserAgent, prop_name)
            if hasattr(prop, "fget") and prop.fget is not None:
                annotations = getattr(prop.fget, "__annotations__", {})
                self.assertIn(
                    "return",
                    annotations,
                    f"Property '{prop_name}' should have return type annotation"
                )

    def test_get_browser_properties_have_type_annotations(self):
        """Test that getBrowser-style properties have return type annotations."""
        from fake_useragent.fake import FakeUserAgent
        
        properties_to_check = ["getChrome", "getEdge", "getFirefox", "getSafari", "getRandom"]
        for prop_name in properties_to_check:
            prop = getattr(FakeUserAgent, prop_name)
            if hasattr(prop, "fget") and prop.fget is not None:
                annotations = getattr(prop.fget, "__annotations__", {})
                self.assertIn(
                    "return",
                    annotations,
                    f"Property '{prop_name}' should have return type annotation"
                )


class TestBasicFunctionality(unittest.TestCase):
    """Test basic functionality still works with type hints added."""

    def test_user_agent_basic_usage(self):
        """Test that basic UserAgent functionality works."""
        from fake_useragent import UserAgent
        
        ua = UserAgent()
        
        # Test string properties
        self.assertIsInstance(ua.chrome, str)
        self.assertIsInstance(ua.firefox, str)
        self.assertIsInstance(ua.random, str)
        
        # Test dict-returning properties
        self.assertIsInstance(ua.getChrome, dict)
        self.assertIsInstance(ua.getFirefox, dict)
        self.assertIsInstance(ua.getRandom, dict)

    def test_load_returns_typed_data(self):
        """Test that load() returns data matching BrowserUserAgentData structure."""
        from fake_useragent.utils import load
        
        data = load()
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)
        
        # Check first item has expected keys
        first_item = data[0]
        expected_keys = ["useragent", "percent", "type", "system", "browser", "version", "os"]
        for key in expected_keys:
            self.assertIn(key, first_item)


if __name__ == "__main__":
    unittest.main()
