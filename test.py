from text_compress import rle_encode, rle_decode, lzw_compress, lzw_decompress, entropy
assert rle_encode("AAABBC") == "3A2BC"
assert rle_decode("3A2BC") == "AAABBC"
assert rle_decode(rle_encode("AABBBCCCC")) == "AABBBCCCC"
assert rle_encode("") == ""
assert rle_encode("ABC") == "ABC"
codes = lzw_compress("ABABABABAB")
assert len(codes) < 10
assert lzw_decompress(codes) == "ABABABABAB"
assert lzw_decompress(lzw_compress("Hello World!")) == "Hello World!"
e = entropy("AAAA")
assert abs(e) < 0.01  # all same = 0 entropy
e2 = entropy("AB")
assert abs(e2 - 1.0) < 0.01
print("text_compress tests passed")
