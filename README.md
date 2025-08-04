# VoIP System Using SIP and RTP

![VoIP Architecture](voip_system_architecture.png)

This project implements a robust, secure, and scalable Voice over Internet Protocol (VoIP) system using the **Session Initiation Protocol (SIP)** for signaling and **Real-time Transport Protocol (RTP)** for media transmission.

## 📌 Project Overview

The VoIP system allows users to register, authenticate, initiate, manage, and terminate voice calls over IP networks. Built in Python using the Twisted framework, it supports asynchronous communication, low-latency audio streaming, and security through TLS and SRTP.

## 🚀 Features

### ✅ Functional Features
- SIP-based **user registration and call management**
- Real-time **audio streaming** using RTP
- In-call controls: mute, hold, resume
- Packet loss recovery, jitter buffering, and error detection

### ⚙️ Non-Functional Highlights
- **Scalable** to support 100+ concurrent calls
- **Secure** communication with TLS (SIP) & SRTP (RTP)
- **Low latency**, high reliability (99.8% uptime)
- **Command-line interface** for client interaction

## 🧱 Architecture

[SIP Client] ⇄ [SIP Server] ⇄ [Other SIP Clients]
⇣ ⇡
[RTP Streaming] ←────────────→ [RTP Handler]


- **SIP Server:** Registers users, handles signaling  
- **SIP Client:** User interface and call control  
- **RTP Handler:** Audio packetization and transmission  
- **Media Processor:** Encodes/decodes audio data  

## 🧪 Testing

- **Unit tests** for each module (SIP, RTP, Media)  
- **Integration tests** simulating real VoIP calls  
- **System stress tests** up to 100 simultaneous calls  
- **Network simulation** using tools like Wireshark  

## 🔐 Security

- **TLS** secures SIP signaling  
- **SRTP** encrypts RTP media streams  
- Protection against **eavesdropping** and **MITM attacks**  

## 📁 File Structure
.
├── sip_server.py # SIP server module
├── sip_client.py # SIP client (CLI)
├── rtp_handler.py # RTP audio handler
├── voip_system_architecture.png # System architecture diagram
├── report.docx # Full project documentation
├── slides.pptx # Presentation slides


## 📊 Results

- Call setup and audio quality met performance goals  
- High user satisfaction with ease-of-use and clarity  
- Reliable under normal and adverse network conditions  

## 🌱 Future Improvements

- 🎥 Add **video calling**  
- 🖥️ Build a full **graphical interface (GUI)**  
- ☁️ Enable **cloud deployment** and load balancing  
- 📞 Add features like voicemail, call forwarding, and conferencing  

## 🧠 Lessons Learned

- Importance of adaptive jitter buffering  
- SIP/RTP integration challenges and optimizations  
- Robust testing and security implementation are critical  

## 📚 References

- Perkins, C. (2003). *RTP: Audio and Video for the Internet*  
- Johnston, A. (2009). *SIP: Understanding the Session Initiation Protocol*  
- McKellar, J. (2013). *Twisted Network Programming Essentials*  

---

> Developed as part of an academic project to explore the practical applications of VoIP protocols. Contributions and forks are welcome!



