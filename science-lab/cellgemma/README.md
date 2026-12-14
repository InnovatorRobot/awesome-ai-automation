# CellGemma

> CellGemma is an open-weights model from Google DeepMind that predicts how a cell's gene expression responds to a drug or genetic perturbation, small enough for a single workstation GPU.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🔴 Advanced | 🧬 Biotech | Experimental (research model) | Free (Apache 2.0) | 1 h |

## Why use it

Wet-lab perturbation screens are slow and expensive. CellGemma lets a team run a **virtual screen first**: describe a cell state and a perturbation (compound + SMILES + concentration, or a gene knockdown) and get a ranked list of the genes most likely to go up or down. Use it to prioritise which compounds or knockdowns to test at the bench, or to sanity-check a hit before ordering reagents.

Use case (🧬): a small biotech screening 200 candidate compounds on one cell line runs CellGemma over all of them overnight, then sends the 20 with the strongest predicted on-pathway signature to the lab.

Key facts:

- Built on the Gemma 4 E4B architecture (about 4.5B effective parameters, BF16 weights), trained on more than 564 million cell states.
- It is **not a chat model**: it emits ranked differentially-expressed genes as `+GENE` / `-GENE` tokens. A dataset-specific *ExpressionDecoder* (shipped in the model repository) turns those into expression vectors.

## Requirements

- Python 3.10+, a CUDA GPU with enough memory for an 8B-parameter BF16 checkpoint (CPU works for testing but is very slow)
- Packages pinned in `requirements.txt`
- Optional: `HF_TOKEN` if your Hugging Face setup requires authentication

## Run it

```bash
pip install -r requirements.txt

# 1. Offline check of the output parser (no GPU, no download):
python run_cellgemma.py --selftest

# 2. Build a prompt following the model card (see "How it works"), then:
python run_cellgemma.py --prompt-file my_prompt.txt --top 25
```

## How it works

1. **Prompt.** Follow the *Getting Started* section of the model card exactly. The prompt has sections in this order: a preamble, the perturbation description, `Source:` (the top 1,000 expressed genes, uppercase HGNC symbols), `Mean Global prediction:`, then `Target:`. Small molecules use `Drug name:`, `Drug SMILES:` and `Concentration:`; knockdowns use `Gene knockdown:` plus a sentence from `kg_sentences.json` in the model repo.
2. **Generate.** [`run_cellgemma.py`](run_cellgemma.py) wraps the prompt in the model's turn markers, tokenizes without adding special tokens, loads `google/cellgemma-e4b` with `AutoModelForCausalLM` in BF16 and samples with the model card's settings (`temperature=0.7`).
3. **Parse.** The script splits the output into up-regulated (`+GENE`) and down-regulated (`-GENE`) lists, in rank order, and prints the top N. For full expression vectors, use the model repo's ExpressionDecoder for your dataset.

## ⚠️ Notes

- Research model: predictions are hypotheses to test, not results. Validate in the lab before any decision.
- Prompt format matters – a malformed prompt still produces gene tokens, just meaningless ones. Copy the structure from the model card.
- The selftest only checks the parser; the model path needs a GPU and a multi-GB download.

## Links

- Model card: <https://huggingface.co/google/cellgemma-e4b>
- DeepMind model page: <https://deepmind.google/models/gemma/cellgemma/>
- Announcement: <https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/>
- Technical report: <https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf>
- Coverage (InfoQ): <https://www.infoq.com/news/2026/12/cellgemma-google-deepmind/>
