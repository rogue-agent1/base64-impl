#!/usr/bin/env python3
"""Base64 encoder/decoder from scratch (no import base64)."""
import sys
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

def b64encode(data):
    if isinstance(data, str): data = data.encode()
    out = []; i = 0
    while i < len(data):
        n = (data[i] << 16) | (data[i+1] << 8 if i+1 < len(data) else 0) | (data[i+2] if i+2 < len(data) else 0)
        out.append(CHARS[(n>>18)&63]); out.append(CHARS[(n>>12)&63])
        out.append(CHARS[(n>>6)&63] if i+1 < len(data) else '=')
        out.append(CHARS[n&63] if i+2 < len(data) else '=')
        i += 3
    return ''.join(out)

def b64decode(s):
    s = s.rstrip('='); lookup = {c:i for i,c in enumerate(CHARS)}
    out = []; i = 0
    while i < len(s):
        n = 0
        for j in range(min(4, len(s)-i)):
            n = (n << 6) | lookup.get(s[i+j], 0)
        pad = 4 - min(4, len(s)-i)
        n <<= (6 * pad)
        out.append((n>>16)&255)
        if pad < 2: out.append((n>>8)&255)
        if pad < 1: out.append(n&255)
        i += 4
    return bytes(out)

def main():
    if "--demo" in sys.argv:
        for text in ["Hello, World!", "Base64 encoding", "abc", ""]:
            enc = b64encode(text); dec = b64decode(enc).decode()
            print(f"'{text}' -> '{enc}' -> '{dec}' {'✓' if dec==text else '✗'}")
    elif len(sys.argv) > 2:
        if sys.argv[1] == "encode": print(b64encode(sys.argv[2]))
        else: print(b64decode(sys.argv[2]).decode())
    else:
        print(b64encode(sys.stdin.buffer.read()))
if __name__=="__main__": main()
