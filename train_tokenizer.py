from model.tokenizer_model import Tokenizer

Tokenizer(
    data_path="data/data.txt",
    vocab_size=500,
    artifacts_path="artifacts",
    train=True
)