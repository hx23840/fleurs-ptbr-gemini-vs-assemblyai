# FLEURS pt-BR ASR Benchmark: Gemini Transcribe 1 vs AssemblyAI Universal-3.5 Pro

Reproducible, sanitized results from a head-to-head Brazilian Portuguese speech-to-text evaluation conducted on **December 11, 2026** by the [Transcrever](https://transcrever.net/) team.

> **Disclosure:** Transcrever uses AssemblyAI Universal-3.5 Pro in production. This benchmark does **not** evaluate AssemblyAI STT-3.7.

## Key Results

Dataset: **Google FLEURS `pt_br` test split** (CC BY 4.0), revision `70bb2e84b976b7e960aa89f1c648e09c59f894dd` — **919 recordings**, `3h 14m 20.1s` total.

| Metric | Gemini Transcribe 1 | Universal-3.5 Pro |
| --- | ---: | ---: |
| Completed files | 918/919 | 919/919 |
| Matched WER (918 pairs) | **2.59%** | 3.25% |
| Word edits / reference words | 556 / 21,464 | 698 / 21,464 |
| Matched CER | 1.26% | 1.51% |
| Char edits / reference chars | 1,334 / 106,174 | 1,606 / 106,174 |
| Failure-inclusive WER (all 919) | 2.64% | 3.25% |
| Median end-to-end time | 1.86 s | 5.81 s |
| P95 end-to-end time | 5.18 s | 8.25 s |
| Est. API cost (all attempts) | US$ 0.5999 | US$ 0.7065 |

- One Gemini request (`fleurs-407`) hit the 180 s local timeout and is preserved without retry.
- WER is a lexical edit-distance metric — **do not subtract WER from 100 to claim a general accuracy percentage**.
- End-to-end latency includes network upload, queue, and 1 s polling for AssemblyAI.
- Costs are rate-based estimates (including the timeout token reservation), not reconciled invoices.

## Speaker Diarization Check & Important Limit

- Google's documentation caps **Gemini Transcribe 1 speaker diarization at 15 minutes per request** (up to 8 speakers), while plain transcription supports up to 8 hours.
- We also ran two public clips from the Brazilian Chamber of Deputies (May 5, 2026, CC BY 4.0): `59.981s` and `84.010s` (mono 16-bit PCM WAV, 16 kHz).
- On the `84.010s` speaker-change clip, both APIs returned 2 neutral labels and placed the second speaker start ("Bom dia a todos") at `63.400s` (Gemini) and `63.403s` (Universal-3.5 Pro). This does not measure DER or validate long interviews.

## Normalization Rules

- Lowercase text, punctuation replaced with spaces, repeated whitespace collapsed.
- Accents remain distinct; CER excludes whitespace.
- Written-out numbers are not normalized to digits (`"vinte"` vs `"20"` may count as an edit).
- Corpus scores sum edits and divide by total reference units (not mean-of-file percentages).
- Verified by two independent edit-distance implementations (Python and TypeScript).

## Data Files

Identical sanitized copies are included in this repository and hosted on `transcrever.net`:
- [`results.csv`](https://transcrever.net/examples/benchmarks/gemini-transcribe-1-pt-br/results.csv) — 1,838 rows (919 × 2 providers)
- [`summary.json`](https://transcrever.net/examples/benchmarks/gemini-transcribe-1-pt-br/summary.json) — aggregate metrics and configuration
- [`manifest.json`](https://transcrever.net/examples/benchmarks/gemini-transcribe-1-pt-br/manifest.json) — SHA-256 hashes and run metadata
- `README.txt` — dataset provenance and scoring notes

## Full Reports

- Português (pt-BR): https://transcrever.net/blog/gemini-transcribe-vs-assemblyai-pt-br
- English: https://transcrever.net/en/blog/gemini-transcribe-vs-assemblyai-pt-br
- 简体中文: https://transcrever.net/zh/blog/gemini-transcribe-vs-assemblyai-pt-br
- 繁體中文: https://transcrever.net/zh-TW/blog/gemini-transcribe-vs-assemblyai-pt-br

## Earlier Baseline

July 2026 historical baseline methodology (pt-BR): https://transcrever.net/como-testamos-transcricao-pt-br
