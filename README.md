# Network Packet Sniffer

A professional-grade network packet sniffer built with Scapy for network analysis and security auditing. Designed for network engineers, security professionals, and students learning network fundamentals.

## Features

✅ **Real-time packet capture** - Live monitoring of network traffic  
✅ **Protocol parsing** - TCP, UDP, DNS, ICMP with detailed analysis  
✅ **Credential detection** - Identify plaintext credential transmission  
✅ **Suspicious pattern detection** - Flag SQL injection, XSS, directory traversal attempts  
✅ **PCAP save/load** - Capture and replay traffic like Wireshark  
✅ **BPF filtering** - Advanced filtering with Berkeley Packet Filter syntax  
✅ **Rich CLI output** - Color-coded, formatted terminal output  
✅ **Comprehensive logging** - File and console logging for auditing  

## Quick Start - Windows

```bash
# 1. Install Npcap from https://nmap.org/npcap/
# 2. Create virtual environment
python -m venv sniff-env
sniff-env\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run (requires admin)
python -m sniffer.cli --interface "Wi-Fi" --count 50
```

## Usage Examples

```bash
# Monitor DNS queries
python -m sniffer.cli --interface "Wi-Fi" --filter "dns"

# Capture HTTP traffic
python -m sniffer.cli --interface "Wi-Fi" --filter "tcp port 80"

# Save to PCAP file
python -m sniffer.cli --interface "Wi-Fi" --output capture.pcap --count 100
```

## Key Components

- **PacketHandler** - Real-time packet processing
- **ProtocolAnalyzer** - TCP/UDP/DNS/ICMP parsing
- **CredentialDetector** - Plaintext credential detection
- **PcapManager** - PCAP file save/load
- **CLI** - Professional command-line interface

## Security & Ethics

✅ Use only on networks you own or have permission to monitor  
✅ Educational/lab environments with authorization  
❌ Do NOT monitor networks without permission  

## License

MIT License

For more details, see SETUP_GUIDE.md and EMPLOYER_PRESENTATION.md