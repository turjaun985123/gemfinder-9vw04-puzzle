import json, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "tools"))
import verify

class TestOracle(unittest.TestCase):
    def test_privkey_one_pubkey(self):
        self.assertEqual(verify.pubkey_compressed(1),
            "0279be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798")
    def test_wif_one(self):
        # compressed WIF for privkey 1 (well-known test vector)
        r = verify.check("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU73sVHnoWn")
        self.assertTrue(r["pubkey"].startswith("0279be66"))
        self.assertFalse(r["hit"])
    def test_base58_rejects_zero(self):
        with self.assertRaises(ValueError):
            verify.b58decode("9vw04")
    def test_data_integrity(self):
        d = json.loads((pathlib.Path(__file__).parent.parent / "data/puzzle.json").read_text())
        self.assertEqual(d["compressed_pubkey"], verify.TARGET_PUB)
        self.assertEqual(d["address"], verify.TARGET_ADDR)
        self.assertEqual(d["prize_sats"], sum(d["utxos_sats"]))
        self.assertEqual(d["grid"]["chars"], d["grid"]["rows_visible"] * d["grid"]["cols"])

if __name__ == "__main__":
    unittest.main()
