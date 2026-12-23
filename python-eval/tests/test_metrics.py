import unittest
from fleurs_ptbr_asr_eval import evaluate_corpus, evaluate_pair, normalize_ptbr


class TestPtBrAsrMetrics(unittest.TestCase):
    def test_normalize_preserves_portuguese_diacritics(self) -> None:
        self.assertEqual(
            normalize_ptbr("Olá, São Paulo! Transcrição 100% revisada."),
            "olá são paulo transcrição 100 revisada",
        )

    def test_pair_and_corpus_metrics(self) -> None:
        exact = evaluate_pair("Bom dia a todos.", "bom dia a todos")
        self.assertEqual(exact.wer, 0.0)
        self.assertEqual(exact.cer, 0.0)

        diff = evaluate_pair("vinte e dois anos", "22 anos")
        self.assertEqual(diff.word.reference_units, 4)
        self.assertGreater(diff.wer, 0.0)

        corpus = evaluate_corpus(
            [
                ("bom dia a todos", "bom dia a todos"),
                ("entrevista gravada em são paulo", "entrevista gravada em sao paulo"),
            ]
        )
        self.assertEqual(corpus.pairs, 2)
        self.assertEqual(corpus.word_edits, 1)
        self.assertEqual(corpus.reference_words, 9)


if __name__ == "__main__":
    unittest.main()
