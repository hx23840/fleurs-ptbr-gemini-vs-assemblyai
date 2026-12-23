"""Zero-dependency Brazilian Portuguese ASR WER/CER evaluation utilities."""

from __future__ import annotations

from dataclasses import dataclass
import re
import unicodedata
from typing import Iterable, Sequence

__all__ = [
    "EditCounts",
    "PairMetrics",
    "CorpusMetrics",
    "normalize_ptbr",
    "levenshtein_counts",
    "evaluate_pair",
    "evaluate_corpus",
]

__version__ = "0.1.0"

_NON_WORD_RE = re.compile(r"[^\w\s]", flags=re.UNICODE)
_UNDERSCORE_RE = re.compile(r"_+")
_SPACE_RE = re.compile(r"\s+")


@dataclass(frozen=True)
class EditCounts:
    substitutions: int
    deletions: int
    insertions: int
    reference_units: int
    hypothesis_units: int

    @property
    def distance(self) -> int:
        return self.substitutions + self.deletions + self.insertions

    @property
    def error_rate(self) -> float:
        if self.reference_units == 0:
            return 0.0 if self.hypothesis_units == 0 else 1.0
        return self.distance / self.reference_units


@dataclass(frozen=True)
class PairMetrics:
    reference_normalized: str
    hypothesis_normalized: str
    word: EditCounts
    character: EditCounts

    @property
    def wer(self) -> float:
        return self.word.error_rate

    @property
    def cer(self) -> float:
        return self.character.error_rate


@dataclass(frozen=True)
class CorpusMetrics:
    pairs: int
    word_edits: int
    reference_words: int
    char_edits: int
    reference_chars: int

    @property
    def wer(self) -> float:
        return 0.0 if self.reference_words == 0 else self.word_edits / self.reference_words

    @property
    def cer(self) -> float:
        return 0.0 if self.reference_chars == 0 else self.char_edits / self.reference_chars


def normalize_ptbr(text: str) -> str:
    """NFKC lowercase normalization preserving Portuguese diacritics."""
    norm = unicodedata.normalize("NFKC", text).lower()
    norm = _NON_WORD_RE.sub(" ", norm)
    norm = _UNDERSCORE_RE.sub(" ", norm)
    return _SPACE_RE.sub(" ", norm).strip()


def levenshtein_counts(ref: Sequence[str], hyp: Sequence[str]) -> EditCounts:
    """Computes exact substitution, deletion, and insertion counts via DP."""
    n, m = len(ref), len(hyp)
    # Each cell stores (distance, substitutions, deletions, insertions)
    prev = [(j, 0, 0, j) for j in range(m + 1)]
    for i in range(1, n + 1):
        curr = [(i, 0, i, 0)] + [(0, 0, 0, 0)] * m
        r_tok = ref[i - 1]
        for j in range(1, m + 1):
            if r_tok == hyp[j - 1]:
                curr[j] = prev[j - 1]
                continue
            sub_d, sub_s, sub_del, sub_ins = prev[j - 1]
            del_d, del_s, del_del, del_ins = prev[j]
            ins_d, ins_s, ins_del, ins_ins = curr[j - 1]
            best = min(sub_d, del_d, ins_d) + 1
            if sub_d + 1 == best:
                curr[j] = (best, sub_s + 1, sub_del, sub_ins)
            elif del_d + 1 == best:
                curr[j] = (best, del_s, del_del + 1, del_ins)
            else:
                curr[j] = (best, ins_s, ins_del, ins_ins + 1)
        prev = curr
    _, subs, dels, inss = prev[m]
    return EditCounts(
        substitutions=subs,
        deletions=dels,
        insertions=inss,
        reference_units=n,
        hypothesis_units=m,
    )


def evaluate_pair(reference: str, hypothesis: str) -> PairMetrics:
    """Evaluates normalized word error rate (WER) and character error rate (CER)."""
    ref_norm = normalize_ptbr(reference)
    hyp_norm = normalize_ptbr(hypothesis)
    ref_words = ref_norm.split(" ") if ref_norm else []
    hyp_words = hyp_norm.split(" ") if hyp_norm else []
    ref_chars = list(ref_norm.replace(" ", ""))
    hyp_chars = list(hyp_norm.replace(" ", ""))
    return PairMetrics(
        reference_normalized=ref_norm,
        hypothesis_normalized=hyp_norm,
        word=levenshtein_counts(ref_words, hyp_words),
        character=levenshtein_counts(ref_chars, hyp_chars),
    )


def evaluate_corpus(pairs: Iterable[tuple[str, str]]) -> CorpusMetrics:
    """Aggregates corpus-level WER and CER (sum of edits / sum of reference units)."""
    count = 0
    w_edits = 0
    w_ref = 0
    c_edits = 0
    c_ref = 0
    for ref, hyp in pairs:
        m = evaluate_pair(ref, hyp)
        count += 1
        w_edits += m.word.distance
        w_ref += m.word.reference_units
        c_edits += m.character.distance
        c_ref += m.character.reference_units
    return CorpusMetrics(
        pairs=count,
        word_edits=w_edits,
        reference_words=w_ref,
        char_edits=c_edits,
        reference_chars=c_ref,
    )
