import unittest
from rtp_handler import RTPPacket

class TestRTPPacket(unittest.TestCase):
    def test_packetization(self):
        # Test the RTP packet creation
        payload = b'hello'  # Example payload
        packet = RTPPacket(payload_type=0, sequence_num=1, timestamp=100)
        rtp_packet = packet.encode(payload)
        self.assertTrue(len(rtp_packet) > len(payload))  # Packet should be larger than payload due to headers

    def test_depacketization(self):
        # Test the RTP depacketization
        payload = b'hello'
        packet = RTPPacket(payload_type=0, sequence_num=1, timestamp=100)
        rtp_packet = packet.encode(payload)
        extracted_payload = packet.decode(rtp_packet)
        self.assertEqual(extracted_payload, payload)

if __name__ == '__main__':
    unittest.main()
