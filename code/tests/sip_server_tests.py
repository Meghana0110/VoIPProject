import unittest
from twisted.internet import defer
from twisted.test import proto_helpers
from sip_server import SIPServer

class TestSIPServer(unittest.TestCase):
    def setUp(self):
        self.server = SIPServer()
        self.transport = proto_helpers.FakeDatagramTransport()
        self.server.transport = self.transport

    def test_register(self):
        # Simulate a REGISTER request
        data = b"REGISTER sip:user@example.com SIP/2.0\r\nTo: <sip:user@example.com>\r\nFrom: <sip:user@example.com>\r\n"
        self.server.datagramReceived(data, ('127.0.0.1', 5060))
        self.assertIn(b"200 OK", self.transport.written[0][0])  # Assuming server responds with 200 OK

    def test_invite(self):
        # Simulate an INVITE request
        data = b"INVITE sip:user@example.com SIP/2.0\r\nTo: <sip:user@example.com>\r\nFrom: <sip:user@example.com>\r\n"
        self.server.datagramReceived(data, ('127.0.0.1', 5060))
        self.assertIn(b"Trying", self.transport.written[0][0])  # Assuming server responds with Trying

    def test_bye(self):
        # Simulate a BYE request
        data = b"BYE sip:user@example.com SIP/2.0\r\nTo: <sip:user@example.com>\r\nFrom: <sip:user@example.com>\r\n"
        self.server.datagramReceived(data, ('127.0.0.1', 5060))
        self.assertIn(b"200 OK", self.transport.written[0][0])  # Assuming server responds with 200 OK

if __name__ == '__main__':
    unittest.main()
