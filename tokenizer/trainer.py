from utils.io import read_text_file
from tokenizer.normalizer import clean_telugu
from tokenizer.bpe import get_stats, merge

def train_bpe(data_path: str, vocab_size: int = 500):
    raw = read_text_file(data_path)
    text = clean_telugu(raw)

    tokens = list(text.encode("utf-8"))
    ids = list(tokens)

    if vocab_size < 256:
        raise ValueError("vocab_size must be >= 256")

    merges = []
    for i in range(vocab_size - 256):
        stats = get_stats(ids)
        if not stats:
            break
        pair = max(stats, key=stats.get)
        idx = 256 + i
        ids = merge(ids, pair, idx)
        merges.append((pair, idx))

    merge_dict = {p: i for p, i in merges}
    merge_rank = {p: r for r, (p, _) in enumerate(merges)}

    return {
        "merges": merges,
        "merge_dict": merge_dict,
        "merge_rank": merge_rank,
        "base_tokens_len": len(tokens),
        "trained_ids_len": len(ids),
        "compression_ratio": len(tokens) / len(ids) if ids else 0.0,
        "vocab_size": 256 + len(merges),
    }