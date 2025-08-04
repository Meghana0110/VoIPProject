import sys
import threading
from twisted.internet import reactor
from twisted.internet.protocol import DatagramProtocol
from twisted.protocols.sip import Request
import pyaudio

# Audio configuration
FORMAT = pyaudio.paInt16  # Audio format (16-bit PCM)
CHANNELS = 1              # Mono audio
RATE = 44100              # Sample rate
CHUNK = 1024              # Frames per buffer

class SIPClient(DatagramProtocol):
    def __init__(self, server_ip, server_port, user):
        self.server_ip = server_ip
        self.server_port = server_port
        self.user = user
        self.pyaudio_instance = pyaudio.PyAudio()
        self.audio_stream = self.pyaudio_instance.open(format=FORMAT, channels=CHANNELS,
                                                       rate=RATE, input=True, output=True,
                                                       frames_per_buffer=CHUNK)

    def startProtocol(self):
        self.register()
        # Start a separate thread for handling audio
        threading.Thread(target=self.handle_audio).start()

    def handle_audio(self):
        try:
            while True:
                data = self.audio_stream.read(CHUNK, exception_on_overflow=False)
                self.transport.write(data, (self.server_ip, self.server_port))
                self.audio_stream.write(data)
        except Exception as e:
            print(f"Audio handling error: {e}")

    def register(self):
        uri = f"sip:{self.user}@{self.server_ip}"
        request = Request(method="REGISTER", uri=uri)
        request.addHeader('to', f"<{uri}>")
        request.addHeader('from', f"<{uri}>")
        request.addHeader('contact', f"<{uri}>")
        self.transport.write(request.toString().encode(), (self.server_ip, self.server_port))

    def datagramReceived(self, datagram, addr):
        # Play the received datagram  audio data
        try:
            self.audio_stream.write(datagram)
        except Exception as e:
            print(f"Error writing audio data: {e}")

def main(user):
    server_ip = '127.0.0.1'
    server_port = 5060
    client = SIPClient(server_ip, server_port, user)
    reactor.listenUDP(0, client)
    reactor.run()

if __name__ == '__main__':
    user = sys.argv[1]
    main(user)
