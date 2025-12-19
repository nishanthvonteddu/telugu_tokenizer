from tokenizer.bpe import get_stats, merge

def encode(text, merge_dict, merge_rank):
    if not text:
        return []

    tokens = list(text.encode("utf-8"))

    while len(tokens) >= 2:
        stats = get_stats(tokens)
        pair = min(stats, key=lambda p: merge_rank.get(p, float("inf")))
        if pair not in merge_dict:
            break
        tokens = merge(tokens, pair, merge_dict[pair])

    return tokens