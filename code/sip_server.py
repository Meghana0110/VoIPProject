from twisted.internet.protocol import DatagramProtocol
from twisted.internet import reactor

class SIPServer(DatagramProtocol):
    def __init__(self):
        self.registered_users = {}

    def datagramReceived(self, datagram, addr):
        if self.looks_like_sip(datagram):
            try:
                message = datagram.decode('utf-8').strip()
                method, rest = message.split(' ', 1)
                user = rest.split(' ')[0].split(':')[1]  # Extracting user from URI
                print(f"Received {method} from {user}@{addr}")
                self.handle_sip(method, user, addr)
            except UnicodeDecodeError:
                print(f"Failed to decode SIP message. Data received: {datagram.hex()}")
        else:
            print(f"Received RTP/binary data from {addr}, datagram is: {datagram}")

    def looks_like_sip(self, data):
        # Simple heuristic: check if it starts with a SIP method
        try:
            snippet = data.decode('utf-8', errors='ignore')
            return snippet.startswith(('REGISTER', 'INVITE', 'ACK', 'BYE', 'OPTIONS', 'CANCEL'))
        except UnicodeDecodeError:
            return False

    def handle_sip(self, method, user, addr):
        if method == 'REGISTER':
            self.handle_register(user, addr)
        elif method == 'INVITE':
            self.handle_invite(user, addr)
        elif method == 'ACK':
            pass  # ACKs do not need responses
        elif method == 'BYE':
            self.handle_bye(user, addr)
        else:
            print(f"Unhandled SIP method {method} from {user}@{addr}")

    def handle_register(self, user, addr):
        self.registered_users[user] = addr
        print(f"User {user} registered at {addr}")

    def handle_invite(self, user, addr):
        if user in self.registered_users:
            print(f"Inviting {user}, ringing...")
        else:
            print(f"No such user: {user}")

    def handle_bye(self, user, addr):
        print(f"Call terminated with {user}")

def main():
    port = 5060
    reactor.listenUDP(port, SIPServer())
    print("SIP server is running on port", port)
    reactor.run()

if __name__ == '__main__':
    main()
