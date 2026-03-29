#!/usr/bin/env python3
"""Text compression utilities. Zero dependencies."""
from collections import Counter

def rle_encode(text):
    if not text: return ""
    result = []; count = 1
    for i in range(1, len(text)):
        if text[i] == text[i-1]: count += 1
        else:
            result.append(f"{count}{text[i-1]}" if count > 1 else text[i-1])
            count = 1
    result.append(f"{count}{text[-1]}" if count > 1 else text[-1])
    return "".join(result)

def rle_decode(encoded):
    result = []; num = ""
    for c in encoded:
        if c.isdigit(): num += c
        else:
            count = int(num) if num else 1
            result.append(c * count); num = ""
    return "".join(result)

def lzw_compress(text):
    dictionary = {chr(i): i for i in range(256)}
    next_code = 256; w = ""; result = []
    for c in text:
        wc = w + c
        if wc in dictionary: w = wc
        else:
            result.append(dictionary[w])
            dictionary[wc] = next_code; next_code += 1
            w = c
    if w: result.append(dictionary[w])
    return result

def lzw_decompress(codes):
    dictionary = {i: chr(i) for i in range(256)}
    next_code = 256; w = chr(codes[0]); result = [w]
    for code in codes[1:]:
        if code in dictionary: entry = dictionary[code]
        elif code == next_code: entry = w + w[0]
        else: raise ValueError(f"Bad code: {code}")
        result.append(entry)
        dictionary[next_code] = w + entry[0]; next_code += 1
        w = entry
    return "".join(result)

def entropy(text):
    import math
    freq = Counter(text); n = len(text)
    return -sum(c/n * math.log2(c/n) for c in freq.values()) if n else 0

if __name__ == "__main__":
    text = "AAABBBCCCDDD"
    enc = rle_encode(text)
    print(f"RLE: '{text}' -> '{enc}' -> '{rle_decode(enc)}'")
