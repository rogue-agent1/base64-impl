from base64_impl import b64encode, b64decode, b64encode_url, b64decode_url
assert b64encode("Hello") == "SGVsbG8="
assert b64decode("SGVsbG8=") == b"Hello"
assert b64encode("") == ""
assert b64decode("") == b""
assert b64encode("a") == "YQ=="
assert b64encode("ab") == "YWI="
assert b64encode("abc") == "YWJj"
assert b64decode(b64encode("test string!")) == b"test string!"
url = b64encode_url("Hello?World!")
assert '+' not in url and '/' not in url and '=' not in url
assert b64decode_url(url) == b"Hello?World!"
print("base64_impl tests passed")
