import json
from pathlib import Path

def save_tokenizer(path, merges, vocab, meta):

    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)

    # Save merges
    with open(path / "merges.json", "w", encoding="utf-8") as f:
        json.dump(merges, f)

    # Save vocab (bytes -> list[int])
    vocab_json = {str(k): list(v) for k, v in vocab.items()}
    with open(path / "vocab.json", "w", encoding="utf-8") as f:
        json.dump(vocab_json, f)

    # Save metadata
    with open(path / "meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f)


def load_tokenizer(path):

    path = Path(path)

    with open(path / "merges.json", "r", encoding="utf-8") as f:
        merges_raw = json.load(f)
        merges = [(tuple(p), idx) for p, idx in merges_raw]

    with open(path / "vocab.json", "r", encoding="utf-8") as f:
        vocab_json = json.load(f)
        vocab = {int(k): bytes(v) for k, v in vocab_json.items()}

    with open(path / "meta.json", "r", encoding="utf-8") as f:
        meta = json.load(f)

    return merges, vocab, meta