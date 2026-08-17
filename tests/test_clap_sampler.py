from pathlib import Path
import re
import unittest


STAGE = Path(__file__).parents[1] / "stage.html"


class ClapSamplerContractTest(unittest.TestCase):
    def test_l_key_starts_four_second_clap_sample(self):
        source = STAGE.read_text(encoding="utf-8")
        pattern = re.compile(
            r'if\s*\(e\.key\s*===\s*"l"\s*\|\|\s*e\.key\s*===\s*"L"\)\s*\{'
            r'(?:(?!\n\s*\}).)*CLAPSAMP\s*=\s*\{\s*until:\s*performance\.now\(\)\s*\+\s*4000,\s*rows:\s*\[\]\s*\}',
            re.DOTALL,
        )
        self.assertIsNotNone(
            pattern.search(source),
            "L must start the dedicated four-second clap recorder",
        )

    def test_clap_sample_reports_gate_wrist_and_knuckle_distances(self):
        source = STAGE.read_text(encoding="utf-8")
        self.assertRegex(source, r'CLAPSAMP\.rows\.push\(\{[^}]*\bw:\s*Math\.hypot',)
        self.assertRegex(source, r'CLAPSAMP\.rows\.push\(\{[^}]*\bm:\s*Math\.hypot',)
        self.assertIn('wmin ${wMin.toFixed(2)}W', source)
        self.assertIn('mmin ${mMin.toFixed(2)}W', source)


if __name__ == "__main__":
    unittest.main()
