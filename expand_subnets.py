#!/usr/bin/env python3
import ipaddress
import sys

# python3 expand_subnets.py subnets.txt

def expand_unique_ipv4(lines):
    """
    Expand IPv4 CIDRs (and single IPv4 addresses) into a unique set of IPv4Address objects.
    Ignores IPv6 lines. Skips blank lines and comments starting with '#'.
    Prints parse errors to stderr and continues.
    """
    seen = set()

    for line_no, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue

        try:
            net = ipaddress.ip_network(line, strict=False)
        except ValueError as e:
            print(f"Invalid subnet on line {line_no}: {line} ({e})", file=sys.stderr)
            continue

        if net.version != 4:
            continue

        # net is an IPv4Network here; iterating yields all IPv4 addresses in the network
        for ip in net:
            seen.add(ip)

    return seen

def main():
    # Read from file if provided, else STDIN
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            lines = f.readlines()
    else:
        lines = sys.stdin.readlines()

    unique_ips = expand_unique_ipv4(lines)

    # Sort numerically by IPv4 integer value
    for ip in sorted(unique_ips, key=int):
        print(ip)

if __name__ == "__main__":
    main()