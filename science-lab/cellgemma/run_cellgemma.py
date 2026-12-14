"""Run CellGemma on one prompt and list the predicted up/down-regulated genes.

Build the prompt by following the model card:
https://huggingface.co/google/cellgemma-e4b  (section "Getting Started")
"""

import argparse
import re

MODEL_ID = "google/cellgemma-e4b"

# Turn markers used by the model card's example. The prompt is tokenized
# with add_special_tokens=False because <bos> is already included here.
TEMPLATE = "<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n"

GENE_TOKEN = re.compile(r"([+-])([A-Z0-9][A-Z0-9.\-]*)")


def parse_genes(text: str) -> tuple[list[str], list[str]]:
    """Split '+GENE' / '-GENE' tokens into ranked up and down lists (first mention wins)."""
    up, down, seen = [], [], set()
    for sign, gene in GENE_TOKEN.findall(text):
        if gene in seen:
            continue
        seen.add(gene)
        (up if sign == "+" else down).append(gene)
    return up, down


def generate(prompt: str, max_new_tokens: int) -> str:
    # Heavy imports only when the model is actually used.
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.bfloat16, device_map="auto")

    inputs = tokenizer(TEMPLATE.format(prompt=prompt), return_tensors="pt", add_special_tokens=False).to(model.device)
    output = model.generate(**inputs, do_sample=True, temperature=0.7, max_new_tokens=max_new_tokens)
    new_tokens = output[0][inputs["input_ids"].shape[1]:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True)


def selftest() -> None:
    up, down = parse_genes("+CDKN1A -MKI67 +GDF15 -E2F1 +CDKN1A -TOP2A")
    assert up == ["CDKN1A", "GDF15"], up
    assert down == ["MKI67", "E2F1", "TOP2A"], down
    print("parser OK:", {"up": up, "down": down})


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt-file", help="prompt built following the model card")
    parser.add_argument("--top", type=int, default=20, help="genes to show per direction")
    parser.add_argument("--max-new-tokens", type=int, default=8192)
    parser.add_argument("--selftest", action="store_true", help="check the parser only")
    args = parser.parse_args()

    if args.selftest:
        selftest()
        return
    if not args.prompt_file:
        parser.error("--prompt-file is required (or use --selftest)")

    with open(args.prompt_file, encoding="utf-8") as f:
        prompt = f.read().strip()

    up, down = parse_genes(generate(prompt, args.max_new_tokens))
    print(f"Predicted UP ({len(up)}):   {', '.join(up[: args.top])}")
    print(f"Predicted DOWN ({len(down)}): {', '.join(down[: args.top])}")


if __name__ == "__main__":
    main()
