# IPv4 Subnet Expander

A small Python script that expands a list of **IPv4 CIDR subnets** (and/or single IPv4 addresses) into a sorted list of **unique IPv4 addresses**.

This is useful when you need a concrete, deduplicated target list (for scanning, inventory, allow/deny lists, or scope validation). Overlapping subnets are automatically collapsed into a unique output set.

---

## Features

- IPv4 only (IPv6 lines are ignored)
- Accepts CIDR subnets and single IPv4 addresses
- Outputs **unique** IPs (overlaps deduplicated)
- Sorted numeric output
- Ignores blank lines and comments (`#`)
- Continues on invalid lines (prints errors to `stderr`)
- Simple file or STDIN usage
- No external dependencies (standard library only)

---

## Requirements

- Python 3.x  
- No external dependencies (uses only the standard library)

---

## Usage

```bash
python3 expand_subnets.py subnets.txt
```