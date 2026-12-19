
# Technical Tool Practice Entries

## Overview

This section of the Incident Handler Journal documents two hands-on network traffic analysis activities completed in 2025 as part of the Google Cybersecurity Professional Certificate.

The activities focus on network packet inspection, protocol analysis, command-line packet capture, traffic filtering, and packet capture file analysis.

| Journal Entry | Activity | Focus Area |
|---|---|---|
| 02 | Packet Analysis with Wireshark | Network packet inspection and protocol analysis |
| 03 | Network Traffic Capture with tcpdump | Command-line packet capture and filtering |

## Entry 02 — Packet Analysis with Wireshark

### Activity Overview

In this guided technical lab, I examined a provided packet capture file using Wireshark to understand how network protocols operate across different layers.

The activity involved applying display filters, examining individual packets, and interpreting network addresses, protocols, ports, and payloads.

### Activity Objectives

- Examine network packets using Wireshark.
- Apply display filters to narrow packet analysis.
- Inspect network protocol information across different layers.
- Interpret network traffic and packet details.

### Tools and Technologies

| Tool or Technology | Application |
|---|---|
| Wireshark | Network packet inspection and analysis |
| PCAP | Packet capture file analysis |
| Ethernet | Data link layer inspection |
| IP | Network layer inspection |
| TCP | Transport layer inspection |
| DNS | Domain name lookup analysis |
| HTTP | Request and payload inspection |

### Tasks Completed

1. Opened a provided `.pcap` file in Wireshark and examined packet summaries.
2. Applied display filters to narrow the displayed network traffic.
3. Examined individual packets across the Frame, Ethernet, IP, and TCP sections.
4. Viewed and interpreted DNS lookups and HTTP request payloads.
5. Used a content-based display filter to identify packets containing specific information.
6. Practiced interpreting TCP flags, IP Time to Live (TTL) values, and TCP sequence numbers.

### Wireshark Display Filters

The following display filter expressions were documented during the original coursework.

| Display Filter | Purpose |
|---|---|
| `ip.addr ==` | Filter packets by a specified IP address |
| `tcp.port ==` | Filter TCP packets by a specified port number |
| `tcp contains "curl"` | Identify TCP packets containing the specified content |

The first two expressions represent filter syntax that requires an IP address or port number to form a complete display filter.

### Packet Information Examined

| Packet Information | Focus of Analysis |
|---|---|
| Frame | Captured packet information |
| Ethernet | Data link layer information |
| IP | Network addresses and TTL values |
| TCP | Port numbers, flags, and sequence numbers |
| DNS | Domain name lookups |
| HTTP | Request information and payloads |

### Skills Demonstrated

- Network packet inspection.
- Wireshark display filtering.
- Network protocol analysis.
- Interpretation of packet headers and payloads.
- Identification of relevant network traffic information.

## Entry 03 — Network Traffic Capture with tcpdump

### Activity Overview

In this guided Linux lab, I practiced using tcpdump to capture and examine network traffic through the command line.

The activity involved identifying available network interfaces, capturing packets, generating HTTP traffic, applying traffic filters, and saving packet data for further analysis.

### Activity Objectives

- Identify available network interfaces.
- Capture network traffic using tcpdump.
- Generate HTTP traffic using curl.
- Filter captured network traffic.
- Save and examine packet capture files.

### Tools and Technologies

| Tool or Technology | Application |
|---|---|
| Linux | Command-line lab environment |
| tcpdump | Network traffic capture and analysis |
| ifconfig | Network interface identification |
| curl | HTTP traffic generation |
| PCAP | Storage and examination of captured packets |
| HTTP | Network traffic generated during the lab |

### Tasks Completed

1. Listed available network interfaces using `ifconfig` and `tcpdump -D`.
2. Captured five packets from the `eth0` interface using tcpdump.
3. Used curl to generate HTTP traffic.
4. Captured port 80 traffic and saved the packet data to `capture.pcap`.
5. Read the saved packet capture file using tcpdump in normal and hexadecimal formats.
6. Practiced filtering and interpreting network traffic.

### Documented Commands and Options

The following commands and command options were recorded in the original activity documentation.

| Command or Option | Purpose |
|---|---|
| `ifconfig` | Display network interface information |
| `tcpdump -D` | List available packet capture interfaces |
| `tcpdump -i eth0 -v -c5` | Capture five packets from eth0 with verbose output |
| `curl` | Generate HTTP traffic during the lab |
| `-w capture.pcap` | Save captured packets to a file |
| `tcpdump -r` | Read packets from a saved capture file |

Some entries represent individual command options or partial command syntax rather than complete executable commands.

### Skills Demonstrated

- Linux command-line tool usage.
- Network interface identification.
- Command-line packet capture.
- Network traffic filtering.
- Packet capture file creation and analysis.
- Interpretation of captured network traffic.

## Learning Outcomes

These activities strengthened my understanding of network traffic analysis using both graphical and command-line cybersecurity tools.

Through Wireshark, I practiced examining packet details, applying display filters, and interpreting network protocols.

Through tcpdump, I practiced identifying network interfaces, capturing network traffic, applying filters, and saving and examining packet capture files within a Linux lab environment.

## Supporting Documentation

- [Incident Handler's Journal](../../Incident%20handler%27s%20journal%20%20%281%29.pdf)

## Conclusion

These guided technical labs demonstrate foundational network security, packet analysis, and Linux command-line skills developed during the Google Cybersecurity Professional Certificate.

The activities, commands, and observations presented in this documentation reflect the original coursework completed in 2025.

---

[Return to Project 06 — Incident Handler Journal](../../README.md)
