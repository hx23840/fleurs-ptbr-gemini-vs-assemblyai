# fleurs-ptbr-asr-eval

Zero-dependency Python utilities and CLI for evaluating **Brazilian Portuguese (`pt-BR`) Automatic Speech Recognition (ASR)** transcripts with NFKC accent-preserving normalization and corpus-level **Word Error Rate (WER)** / **Character Error Rate (CER)** edit alignment.

Built for reproducing the 919-recording **FLEURS `pt_br`** evaluation published by [**Transcrever**](https://transcrever.net/):

- **English Benchmark Report:** [Gemini Transcribe 1 vs. AssemblyAI Universal-3.5 Pro on 919 Brazilian Portuguese Recordings](https://transcrever.net/en/blog/gemini-transcribe-vs-assemblyai-pt-br)
- **Relatório em Português (`pt-BR`):** [Testamos o Gemini Transcribe 1 vs. AssemblyAI em 919 áudios em português do Brasil](https://transcrever.net/blog/gemini-transcribe-vs-assemblyai-pt-br)
- **Methodology & Speaker-Switch Clips:** [Como testamos transcrição automática em português do Brasil](https://transcrever.net/como-testamos-transcricao-pt-br)

## Install

```bash
pip install fleurs-ptbr-asr-eval
```

## Python API

```python
from fleurs_ptbr_asr_eval import evaluate_pair, evaluate_corpus, normalize_ptbr

pair = evaluate_pair(
    "A entrevista foi gravada em São Paulo.",
    "a entrevista foi gravada em sao paulo",
)
print(f"WER={pair.wer:.2%}, CER={pair.cer:.2%}")

corpus = evaluate_corpus([
    ("Bom dia a todos", "Bom dia a todos"),
    ("Revisão de áudio longo", "Revisão de áudio curto"),
])
print(corpus.wer, corpus.word_edits, corpus.reference_words)
```

## CLI Usage

Evaluate any CSV containing reference and hypothesis columns (grouped optionally by `provider`):

```bash
fleurs-ptbr-eval results.csv --matched-only
```

## License

MIT © [Transcrever](https://transcrever.net/)
