"""bluepy is the optional "scan" extra. No live Bluetooth."""

import sys
import unittest
from unittest import mock

from ruuvitag import RuuviDaemon, RuuviTag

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


if __name__ == "__main__":
    unittest.main()
