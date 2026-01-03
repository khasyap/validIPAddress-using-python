def validIPAddress(proxy: str) -> str:
    if not proxy:
        return "Neither"

    # Check IPv4
    if proxy.count('.') == 3:
        parts = proxy.split('.')
        if len(parts) == 4:
            for p in parts:
                if not p.isdigit():
                    break
                if len(p) > 1 and p[0] == '0':
                    break
                if not 0 <= int(p) <= 255:
                    break
            else:
                return "IPv4"

    # Check IPv6
    if proxy.count(':') == 7:
        parts = proxy.split(':')
        hex_digits = set("0123456789abcdefABCDEF")
        if len(parts) == 8:
            for p in parts:
                if not (1 <= len(p) <= 4):
                    break
                if not all(c in hex_digits for c in p):
                    break
            else:
                return "IPv6"

    return "Neither"
