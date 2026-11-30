"""Pruebas unitarias para verificar la corrección de las tres implementaciones de LCS."""

import unittest

from src.lcs_dp import lcs_dp
from src.lcs_hirschberg import lcs_hirschberg
from src.lcs_recursive import lcs_recursive


def is_subsequence(sub: str, target: str) -> bool:
    """Comprueba si `sub` es subsecuencia de `target`."""
    it = iter(target)
    return all(char in it for char in sub)


class TestLCSAlgorithms(unittest.TestCase):
    def assert_valid_lcs(self, x: str, y: str, candidate: str, expected_len: int) -> None:
        self.assertEqual(len(candidate), expected_len)
        self.assertTrue(is_subsequence(candidate, x), f"'{candidate}' no es subsecuencia de '{x}'")
        self.assertTrue(is_subsequence(candidate, y), f"'{candidate}' no es subsecuencia de '{y}'")

    def test_empty_strings(self) -> None:
        self.assertEqual(lcs_recursive("", "ABC"), "")
        self.assertEqual(lcs_hirschberg("", "ABC"), "")
        self.assertEqual(lcs_dp("", "ABC"), "")

    def test_classic_example(self) -> None:
        x = "ABCBDAB"
        y = "BDCABA"
        # LCS válidas tienen longitud 4 ("BCBA", "BDAB", "BCAB")
        self.assert_valid_lcs(x, y, lcs_recursive(x, y), 4)
        self.assert_valid_lcs(x, y, lcs_hirschberg(x, y), 4)
        self.assert_valid_lcs(x, y, lcs_dp(x, y), 4)

    def test_hirschberg_matches_dp_on_medium_strings(self) -> None:
        x = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
        y = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
        seq_h = lcs_hirschberg(x, y)
        seq_dp = lcs_dp(x, y)
        self.assertEqual(len(seq_h), len(seq_dp))
        self.assert_valid_lcs(x, y, seq_h, len(seq_dp))
        self.assert_valid_lcs(x, y, seq_dp, len(seq_dp))


if __name__ == "__main__":
    unittest.main()