import unittest
from sip_client import SIPClient
from twisted.test import proto_helpers

class TestSIPClient(unittest.TestCase):
    def setUp(self):
        self.client = SIPClient('127.0.0.1', 5060, 'user@example.com')
        self.transport = proto_helpers.FakeDatagramTransport()
        self.client.transport = self.transport

    def test_send_register(self):
        self.client.register()
        sent_data = self.transport.written[0][0].decode()
        self.assertIn("REGISTER", sent_data)

    def test_receive_ok(self):
        response = b"SIP/2.0 200 OK\r\n"
        self.client.datagramReceived(response, ('127.0.0.1', 5060))
        # Check client state or response handling as necessary

if __name__ == '__main__':
    unittest.main()
