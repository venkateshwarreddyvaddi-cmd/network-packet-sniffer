# Tests for the packet sniffer
import unittest
from sniffer.sniffer import PacketSniffer

class TestPacketSniffer(unittest.TestCase):
    def test_sniffer_initialization(self):
        sniffer = PacketSniffer()
        self.assertIsNotNone(sniffer)

if __name__ == '__main__':
    unittest.main()
