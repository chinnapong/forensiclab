#!/usr/bin/env python3
"""Print one line for every DNS message on UDP port 53 in a classic Ethernet PCAP."""
import ipaddress
import struct
import sys

with open(sys.argv[1], "rb") as stream:
    stream.read(24)
    frame = 0
    while header := stream.read(16):
        frame += 1
        sec, usec, size, _ = struct.unpack("<IIII", header)
        packet = stream.read(size)
        if packet[12:14] != b"\x08\x00" or packet[23] != 17:
            continue
        start = 14 + (packet[14] & 15) * 4
        sport, dport = struct.unpack("!HH", packet[start:start + 4])
        if 53 not in (sport, dport):
            continue
        dns = packet[start + 8:]
        number, flags = struct.unpack("!HH", dns[:4])
        labels, at = [], 12
        while dns[at]:
            labels.append(dns[at + 1:at + 1 + dns[at]].decode())
            at += 1 + dns[at]
        kind = "query" if not flags & 0x8000 else f"answer rcode={flags & 15}"
        src = ipaddress.ip_address(packet[26:30])
        dst = ipaddress.ip_address(packet[30:34])
        print(frame, f"{sec}.{usec:06}", src, dst, number,
              ".".join(labels), kind)
