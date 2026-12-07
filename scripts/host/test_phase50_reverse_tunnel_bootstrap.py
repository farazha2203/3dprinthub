"""Regression checks that detached watchdog children do not retain flock fd 3."""

from pathlib import Path
import unittest


BOOTSTRAP = Path(__file__).with_name("phase50_reverse_tunnel_bootstrap.sh")


class ReverseTunnelBootstrapFlockTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = BOOTSTRAP.read_text(encoding="utf-8")

    def test_detached_bridge_closes_watchdog_lock_descriptor(self):
        self.assertIn('> "$BRIDGE_LOG" 2>&1 < /dev/null 3>&- &', self.source)

    def test_detached_reverse_ssh_closes_watchdog_lock_descriptor(self):
        self.assertIn('> "$TUNNEL_LOG" 2>&1 < /dev/null 3>&- &', self.source)

    def test_both_background_children_close_descriptor_three(self):
        self.assertEqual(self.source.count("3>&- &"), 2)


if __name__ == "__main__":
    unittest.main()
