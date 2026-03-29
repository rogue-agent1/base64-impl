#!/usr/bin/env python3
"""Base64 encoder/decoder from scratch. Zero dependencies."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

def b64encode(data):
    if isinstance(data, str): data = data.encode()
    result = []; i = 0
    while i < len(data):
        b1 = data[i]; b2 = data[i+1] if i+1 < len(data) else 0; b3 = data[i+2] if i+2 < len(data) else 0
        n = (b1 << 16) | (b2 << 8) | b3
        result.append(ALPHABET[(n >> 18) & 63])
        result.append(ALPHABET[(n >> 12) & 63])
        result.append(ALPHABET[(n >> 6) & 63] if i+1 < len(data) else '=')
        result.append(ALPHABET[n & 63] if i+2 < len(data) else '=')
        i += 3
    return "".join(result)

def b64decode(s):
    s = s.rstrip('=')
    result = []; i = 0
    while i < len(s):
        vals = [ALPHABET.index(s[j]) if j < len(s) else 0 for j in range(i, i+4)]
        n = (vals[0]<<18)|(vals[1]<<12)|(vals[2]<<6)|vals[3]
        result.append((n>>16)&255)
        if i+2 < len(s): result.append((n>>8)&255)
        if i+3 < len(s): result.append(n&255)
        i += 4
    return bytes(result)

def b64encode_url(data):
    return b64encode(data).replace('+','-').replace('/','_').rstrip('=')

def b64decode_url(s):
    s = s.replace('-','+').replace('_','/')
    s += '=' * (4 - len(s) % 4) if len(s) % 4 else ''
    return b64decode(s)

if __name__ == "__main__":
    import sys
    text = " ".join(sys.argv[1:]) or "Hello, World!"
    enc = b64encode(text)
    print(f"Encoded: {enc}")
    print(f"Decoded: {b64decode(enc).decode()}")
