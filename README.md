---
title: Telugu Tokenizer
emoji: 🧠
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: "4.44.1"
app_file: app.py
pinned: false
---


<img width="641" height="133" alt="Screenshot 2025-12-19 at 3 08 31 PM" src="https://github.com/user-attachments/assets/9e545985-ab51-4685-b778-de620f5359fa" />


# Telugu Byte-Pair Encoding (BPE) Tokenizer — From Scratch

This repository contains a fully functional Byte-Pair Encoding (BPE) tokenizer implemented from first principles for Telugu (and mixed Telugu–English) text.

## What This Project Does

Pipeline:

raw text → normalization → UTF-8 bytes → BPE training (pair counting + merges) → vocabulary construction → encoder → decoder

Lossless property:

decode(encode(text)) == text

## How to Run (Hugging Face Spaces)

1. Ensure the repo contains:
   - `app.py`
   - `requirements.txt`
   - `data/data.txt`
   - `model/`, `tokenizer/`, `utils/`

2. Spaces will run:
   - `pip install -r requirements.txt`
   - `python app.py`

3. Open the Space UI:
   - Encode: text → token IDs
   - Decode: token IDs → text
   - Metrics: vocabulary size and compression ratio

## How to Run Locally

```bash
pip install -r requirements.txt
python app.py

# Telugu Byte-Pair Encoding (BPE) Tokenizer — From Scratch

This repository contains a **fully functional Byte-Pair Encoding (BPE) tokenizer**
implemented from first principles for Telugu (and mixed Telugu–English) text.

The implementation includes:
- text normalization
- byte-level tokenization (UTF-8)
- BPE training (pair statistics + merges)
- vocabulary construction
- encoding (text → token IDs)
- decoding (token IDs → text)
- a Hugging Face Spaces demo (Gradio)

No external tokenizer libraries are used.

---

## 1. What This Project Does

This tokenizer follows the exact pipeline below:
raw text
→ normalization
→ UTF-8 byte encoding
→ BPE training (pair counting + merging)
→ vocabulary construction
→ encoder
→ decoder

---

## 2. Repository Structure
my-tokenizer-space/
├── app.py                     # Hugging Face Spaces entry (Gradio UI)
├── requirements.txt           # Python dependencies
├── README.md                  # Documentation
│
├── data/
│   └── data.txt               # Training corpus
│
├── model/
│   ├── init.py
│   └── tokenizer_model.py     # High-level tokenizer wrapper
│
├── tokenizer/
│   ├── init.py
│   ├── normalizer.py          # Telugu text normalization
│   ├── bpe.py                 # BPE pair statistics + merge operation
│   ├── trainer.py             # BPE training loop
│   ├── encoder.py             # Text → token IDs
│   ├── decoder.py             # Token IDs → text
│   └── vocab.py               # Vocabulary construction
│
└── utils/
├── init.py
└── io.py                  # File I/O utilities

All directories are Python packages (`__init__.py` included) to ensure reliable imports
on Hugging Face Spaces.

---

## 3. Core Design Decisions

### 3.1 Byte-Level Base Vocabulary
- Initial vocabulary consists of token IDs `0–255`
- Each token corresponds to a single UTF-8 byte
- Guarantees Unicode safety (no unknown characters)

### 3.2 BPE on Bytes
- BPE is applied directly on byte sequences
- New tokens represent concatenations of byte sequences
- Vocabulary grows beyond 256 via learned merges

### 3.3 Separation of Concerns
- **trainer.py**: learns merges and statistics
- **encoder.py**: applies learned merges
- **decoder.py**: reconstructs text
- **tokenizer_model.py**: exposes a clean public API
- **app.py**: UI only (no tokenizer logic)

---

## 4. Text Normalization

Normalization is implemented in `tokenizer/normalizer.py`.

Steps include:
- removal of zero-width Unicode characters
- filtering to Telugu, English, digits, and punctuation
- whitespace normalization
- line break normalization

Normalization is applied **before BPE training**.

---

## 5. BPE Training

BPE training happens in `tokenizer/trainer.py`.

Algorithm:
1. Convert normalized text to UTF-8 bytes
2. Count adjacent token pairs
3. Select the most frequent pair
4. Assign a new token ID
5. Replace all occurrences of that pair
6. Repeat until target vocabulary size is reached

Training outputs:
- merge rules
- merge priority (rank)
- final vocabulary size
- compression ratio

---

## 6. Encoding

Encoding is implemented in `tokenizer/encoder.py`.

Steps:
1. Convert input text to UTF-8 bytes
2. Iteratively apply highest-priority learned merge
3. Stop when no learned merge applies

Output:
- list of integer token IDs

---

## 7. Decoding

Decoding is implemented in `tokenizer/decoder.py`.

Steps:
1. Map token IDs to byte sequences
2. Concatenate bytes
3. Decode UTF-8 bytes back to text

Decoding is deterministic and lossless.

---

## 8. High-Level Tokenizer API

`model/tokenizer_model.py` exposes a clean interface:

```python
tokenizer = Tokenizer("data/data.txt", vocab_size=500)
ids = tokenizer.encode("వికీపీడియా")
text = tokenizer.decode(ids)

## 9. Hugging Face Spaces Deployment

The tokenizer is deployed using Gradio.

app.py behavior:
	•	trains the tokenizer once at startup
	•	exposes encode/decode functionality via UI
	•	displays training metrics (compression, vocab size)

Requirements:
	•	Space type: Gradio
	•	Python version: default
	•	File paths must be relative

## 10. How to Run Locally
    pip install -r requirements.txt
    python app.py

## 11. Dependencies
    gradio

## 12. Notes and Limitations
	•	BPE training happens at startup; large corpora will increase load time
	•	Tokenizer is intended for research / educational use
	•	No pretrained tokenizer formats are exported yet



## how to run this application in HUGGINGFACE SPACES	
	Step 1 : Go to model and create a space in huggingface spaces
	Step 2 : Huggingspace will create a repo for you.
	Step 3 : create a acess token in the space and keep it safe
	Step 4 : open this github repo in your local
	step 4 : Clone the huggingface repo in your local ( huggingface username , password( access token ))
	step 5 : clone and push the code 
	step 6 : you will see the app building in the hugggingface UI
