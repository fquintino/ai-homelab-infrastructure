#!/usr/bin/env python3

import io
import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout

import diagnostic


class RemoteConfigTests(unittest.TestCase):
    def test_environment_overrides(self):
        env = {
            "DIAGNOSTIC_REMOTE_HOST": "test@example.com",
            "DIAGNOSTIC_SSH_KEY": "~/.ssh/test_key",
            "DIAGNOSTIC_CLI": "/tmp/container",
        }
        with patch.dict(os.environ, env, clear=False):
            config = diagnostic.get_remote_config()

        self.assertEqual(config["host"], "test@example.com")
        self.assertEqual(config["ssh_key"], os.path.expanduser("~/.ssh/test_key"))
        self.assertEqual(config["cli"], "/tmp/container")

    def test_missing_ssh_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = {
                "host": "example@test",
                "ssh_key": os.path.join(tmp, "missing-key"),
                "cli": "/tmp/container",
            }
            with self.assertRaisesRegex(RuntimeError, "SSH key not found"):
                diagnostic.run_remote_command("true", config)

    def test_ssh_command_uses_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            key = os.path.join(tmp, "id_test")
            with open(key, "w", encoding="utf-8") as handle:
                handle.write("test-key")

            config = {
                "host": "example@test",
                "ssh_key": key,
                "cli": "/tmp/container",
            }
            with patch.object(diagnostic.subprocess, "run") as run:
                run.return_value.stdout = "ok"
                result = diagnostic.run_remote_command("echo ok", config)

        self.assertEqual(result, "ok")
        command = run.call_args.args[0]
        self.assertEqual(
            command[:5],
            ["ssh", "-i", key, "-o", "BatchMode=yes"],
        )
        self.assertIn("example@test", command)
        self.assertIn("echo ok", command)

    def test_get_apple_container_info_uses_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            key = os.path.join(tmp, "id_test")
            with open(key, "w", encoding="utf-8") as handle:
                handle.write("test-key")

            config = {
                "host": "example@test",
                "ssh_key": key,
                "cli": "/tmp/container",
            }
            with patch.object(diagnostic.subprocess, "run") as run:
                run.return_value.stdout = "[]"
                diagnostic.get_apple_container_info(config)

        command = run.call_args.args[0]
        self.assertIn("'/tmp/container' list --format json", command[-1])


class AppleContainerSummaryTests(unittest.TestCase):
    def test_container_summary(self):
        containers = [
            {
                "id": "abc123",
                "status": {"state": "running"},
                "configuration": {
                    "image": {"reference": "nginx:latest"},
                    "publishedPorts": [
                        {"hostPort": 8080, "containerPort": 80, "proto": "tcp"}
                    ],
                },
            }
        ]
        with patch.object(
            diagnostic,
            "get_apple_container_info",
            return_value=containers,
        ):
            summary = diagnostic.get_apple_container_summary({})

        self.assertEqual(len(summary), 1)
        self.assertEqual(summary[0]["id"], "abc123")
        self.assertEqual(summary[0]["state"], "running")
        self.assertEqual(summary[0]["image"], "nginx:latest")
        self.assertEqual(
            summary[0]["ports"],
            containers[0]["configuration"]["publishedPorts"],
        )

    def test_stats_summary(self):
        stats = [
            {
                "id": "abc123",
                "memoryLimitBytes": 2 * 1024**3,
                "memoryUsageBytes": 1 * 1024**3,
                "cpuUsageUsec": 1_500_000,
                "numProcesses": 4,
            }
        ]
        with patch.object(
            diagnostic,
            "get_apple_container_stats",
            return_value=stats,
        ):
            summary = diagnostic.get_apple_container_stats_summary({})

        self.assertEqual(summary[0]["memory_usage_gb"], 1.0)
        self.assertEqual(summary[0]["memory_limit_gb"], 2.0)
        self.assertEqual(summary[0]["memory_percent"], 50.0)
        self.assertEqual(summary[0]["cpu_usage_seconds"], 1.5)
        self.assertEqual(summary[0]["processes"], 4)

    def test_local_mode_skips_remote(self):
        containers, stats = diagnostic.collect_apple_container_data({}, local=True)

        self.assertEqual(containers, [])
        self.assertEqual(stats, [])

    def test_remote_error_returns_empty(self):
        with patch.object(
            diagnostic,
            "get_apple_container_stats_summary",
            side_effect=RuntimeError("boom"),
        ):
            containers, stats = diagnostic.collect_apple_container_data(
                {},
                local=False,
            )

        self.assertEqual(containers, [])
        self.assertEqual(stats, [])


class MainLocalTests(unittest.TestCase):
    def test_local_mode_does_not_call_remote(self):
        with patch.object(sys, "argv", ["diagnostic.py", "--local"]), patch.object(
            diagnostic,
            "get_default_route",
            return_value={"gateway": "127.0.0.1", "interface": "lo0"},
        ), patch.object(
            diagnostic,
            "check_gateway_connectivity",
            return_value=True,
        ), patch.object(
            diagnostic,
            "check_dns_resolution",
            return_value=True,
        ), patch.object(
            diagnostic,
            "check_network_reachability",
            return_value=True,
        ), patch.object(
            diagnostic,
            "get_network_info",
            return_value=[],
        ), patch.object(
            diagnostic,
            "get_memory_info",
            return_value={},
        ), patch.object(
            diagnostic,
            "get_disk_info",
            return_value={},
        ), patch.object(
            diagnostic,
            "collect_apple_container_data",
        ) as collect:
            with redirect_stdout(io.StringIO()):
                diagnostic.main()

        collect.assert_not_called()


if __name__ == "__main__":
    unittest.main()