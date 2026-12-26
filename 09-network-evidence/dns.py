#!/usr/bin/env python3
"""Print compact DNS fields from the fixed Ethernet/IPv4/UDP PCAP."""
import ipaddress
import struct
import sys


def read_name(data, offset):
    labels = []
    while data[offset]:
        length = data[offset]
        offset += 1
        labels.append(data[offset:offset + length].decode("ascii"))
        offset += length
    return ".".join(labels)


with open(sys.argv[1], "rb") as stream:
    stream.read(24)
    frame = 0
    while header := stream.read(16):
        frame += 1
        sec, usec, captured, _ = struct.unpack("<IIII", header)
        packet = stream.read(captured)
        ip = packet[14:]
        header_length = (ip[0] & 15) * 4
        source = str(ipaddress.ip_address(ip[12:16]))
        destination = str(ipaddress.ip_address(ip[16:20]))
        udp = ip[header_length:]
        source_port, destination_port = struct.unpack("!HH", udp[:4])
        dns = udp[8:]
        transaction, flags = struct.unpack("!HH", dns[:4])
        name = read_name(dns, 12)
        response = bool(flags & 0x8000)
        result = "QUERY"
        if response:
            result = "NXDOMAIN" if flags & 15 == 3 else "ANSWER"
        print(f"{frame} {source}:{source_port} > "
              f"{destination}:{destination_port}")
        print(f"  id={transaction} {result} {name}")
