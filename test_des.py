import unittest

from des import encrypt_bytes, decrypt_bytes, unpad


class PaddingValidationTests(unittest.TestCase):
    def test_round_trip_various_lengths(self):
        key = bytes.fromhex("133457799bbcdff1")
        for plaintext in (b"", b"12345678", b"hello", b"a" * 17):
            with self.subTest(length=len(plaintext)):
                self.assertEqual(decrypt_bytes(encrypt_bytes(plaintext, key), key), plaintext)

    def test_rejects_non_aligned_ciphertext(self):
        with self.assertRaises(ValueError):
            decrypt_bytes(b"short", b"12345678")

    def test_rejects_empty_ciphertext(self):
        with self.assertRaises(ValueError):
            decrypt_bytes(b"", b"12345678")

    def test_rejects_bad_padding_length(self):
        with self.assertRaises(ValueError):
            unpad(b"abcdefgh\x00")

    def test_rejects_inconsistent_padding_bytes(self):
        with self.assertRaises(ValueError):
            unpad(b"abcdef\x01\x02")

    def test_rejects_padding_larger_than_block(self):
        with self.assertRaises(ValueError):
            unpad(b"abcdefgh\x09")


if __name__ == "__main__":
    unittest.main()
