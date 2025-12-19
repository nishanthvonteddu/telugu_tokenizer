def build_vocab_from_merges(merges):
    vocab = {i: bytes([i]) for i in range(256)}
    for (p0, p1), idx in merges:
        vocab[idx] = vocab[p0] + vocab[p1]
    return vocab