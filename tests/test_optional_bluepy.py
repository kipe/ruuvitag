"""bluepy is the optional "scan" extra. No live Bluetooth."""

import ast
import os
import sys
import unittest
from unittest import mock

from ruuvitag import RuuviDaemon, RuuviTag

SETUP_PY = os.path.join(os.path.dirname(os.path.dirname(__file__)), "setup.py")

# A None entry in sys.modules makes the import fail, even if bluepy is installed.
WITHOUT_BLUEPY = {"bluepy": None, "bluepy.btle": None}


class MissingBluepyTests(unittest.TestCase):
    def assert_scan_extra_hint(self, context):
        message = str(context.exception)
        self.assertIn("ruuvitag[scan]", message)
        self.assertIn("bluepy", message)
        self.assertIsInstance(context.exception.__cause__, ImportError)

    def test_scan_raises_helpful_import_error(self):
        with mock.patch.dict(sys.modules, WITHOUT_BLUEPY):
            with self.assertRaises(ImportError) as context:
                list(RuuviTag.scan())
        self.assert_scan_extra_hint(context)

    def test_daemon_start_raises_helpful_import_error(self):
        daemon = RuuviDaemon()
        with mock.patch.dict(sys.modules, WITHOUT_BLUEPY):
            with self.assertRaises(ImportError) as context:
                daemon.start()
        self.assert_scan_extra_hint(context)
        self.assertFalse(daemon.is_alive())

    def test_daemon_run_raises_helpful_import_error(self):
        with mock.patch.dict(sys.modules, WITHOUT_BLUEPY):
            with self.assertRaises(ImportError) as context:
                RuuviDaemon().run()
        self.assert_scan_extra_hint(context)


@unittest.skipUnless(os.path.exists(SETUP_PY), "setup.py not available")
class RequirementsTests(unittest.TestCase):
    def setup_kwargs(self):
        with open(SETUP_PY) as handle:
            tree = ast.parse(handle.read())
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "setup"
            ):
                return {
                    keyword.arg: ast.literal_eval(keyword.value)
                    for keyword in node.keywords
                    if keyword.arg in ("install_requires", "extras_require")
                }
        self.fail("setup() call not found in setup.py")

    def test_bluepy_is_only_in_scan_extra(self):
        kwargs = self.setup_kwargs()
        base = [req.lower() for req in kwargs["install_requires"]]
        self.assertFalse([req for req in base if "bluepy" in req])
        scan = [req.lower() for req in kwargs["extras_require"]["scan"]]
        self.assertTrue([req for req in scan if req.startswith("bluepy")])


if __name__ == "__main__":
    unittest.main()
