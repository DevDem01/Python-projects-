import caesar_cipher
import caesar_art


assert caesar_cipher.caesar("hello", 3, "encode") == "khoor"
assert caesar_cipher.caesar("khoor", 3, "decode") == "hello"
assert caesar_cipher.caesar("xyz", 3, "encode") == "abc"
assert caesar_cipher.caesar("abc", 3, "decode") == "xyz"
assert caesar_cipher.caesar("abc123!", 1, "encode") == "bcd123!"
