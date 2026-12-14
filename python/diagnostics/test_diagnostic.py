#!/usr/bin/env python3

import io
import sys
import unittest
from unittest.mock import patch
from contextlib import redirect_stderr, redirect_stdout

import diagnostic


class MainTests(unittest.TestCase):
    def test_main_does_not_include_apple_containers(self):
        with patch.object(sys, "argv", ["diagnostic.py"]), \
             patch.object(
                 diagnostic,
                 "get_default_route",
                 return_value={"gateway": "127.0.0.1", "interface": "lo0"},
             ), \
             patch.object(
                 diagnostic,
                 "check_gateway_connectivity",
                 return_value=True,
             ), \
             patch.object(
                 diagnostic,
                 "check_dns_resolution",
                 return_value=True,
             ), \
             patch.object(
                 diagnostic,
                 "check_network_reachability",
                 return_value=True,
             ), \
             patch.object(
                 diagnostic,
                 "get_network_info",
                 return_value=[],
             ), \
             patch.object(
                 diagnostic,
                 "get_memory_info",
                 return_value={},
             ), \
             patch.object(
                 diagnostic,
                 "get_disk_info",
                 return_value={},
             ):
            with redirect_stdout(io.StringIO()) as output:
                diagnostic.main()

        self.assertNotIn("Apple Containers", output.getvalue())

    def test_local_option_is_gone(self):
        with patch.object(sys, "argv", ["diagnostic.py", "--local"]), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                diagnostic.parse_args()


if __name__ == "__main__":
    unittest.main()
