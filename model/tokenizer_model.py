from pathlib import Path

from tokenizer.trainer import train_bpe
from tokenizer.encoder import encode as _encode
from tokenizer.decoder import decode as _decode
from tokenizer.vocab import build_vocab_from_merges
from tokenizer.serialization import save_tokenizer, load_tokenizer


class Tokenizer:
    def __init__(
        self,
        data_path=None,
        vocab_size=500,
        artifacts_path="artifacts",
        train=False,
    ):
        self.artifacts_path = Path(artifacts_path)

        if train:
            if data_path is None:
                raise ValueError("data_path must be provided when train=True")
            self._train_and_save(data_path, vocab_size)
        else:
            self._load()

    # ---------- training ----------
    def _train_and_save(self, data_path, vocab_size):
        info = train_bpe(data_path, vocab_size)

        self.merges = info["merges"]
        self.merge_dict = info["merge_dict"]
        self.merge_rank = info["merge_rank"]

        self.vocab = build_vocab_from_merges(self.merges)

        meta = {
            "vocab_size": info["vocab_size"],
            "type": "byte-bpe",
            "version": "1.0",
        }

        save_tokenizer(
            self.artifacts_path,
            self.merges,
            self.vocab,
            meta,
        )

    # ---------- loading ----------
    def _load(self):
        self.merges, self.vocab, meta = load_tokenizer(self.artifacts_path)
        self.merge_dict = {pair: idx for pair, idx in self.merges}
        self.merge_rank = {pair: i for i, (pair, _) in enumerate(self.merges)}

    # ---------- API ----------
    def encode(self, text):
        return _encode(text, self.merge_dict, self.merge_rank)

    def decode(self, ids):
        return _decode(ids, self.vocab)