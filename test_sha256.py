# Contains AI-generated lines (Gemini)
import unittest # [AI]
from mysha.sha256 import sha256 # [AI]


def avalanche_bits_artificial(text1, text2): # [AI]
    h1 = int(sha256(text1), 16) # [AI]
    h2 = int(sha256(text2), 16) # [AI]
    return bin(h1 ^ h2).count("1") # [AI]


class TestSha256(unittest.TestCase): # [AI]
    def test_empty(self): # [AI]
        self.assertEqual( # [AI]
            sha256(""), # [AI]
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", # [AI]
        ) # [AI]

    def test_abc(self): # [AI]
        self.assertEqual( # [AI]
            sha256("abc"), # [AI]
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", # [AI]
        ) # [AI]

    def test_avalanche(self): # [AI]
        changed = avalanche_bits_artificial("hello", "hellp") # [AI]
        print(f"\nAvalanche effect ('hello' vs 'hellp'): {changed}/256 bits changed") # [AI]
        self.assertGreater(changed, 80) # [AI]


if __name__ == "__main__": # [AI]
    unittest.main() # [AI]