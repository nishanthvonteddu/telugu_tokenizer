import gradio as gr
from model.tokenizer_model import Tokenizer

# Load FROZEN tokenizer (tiktoken-style)
tokenizer = Tokenizer(artifacts_path="artifacts")

def encode_text(text):
    return tokenizer.encode(text)

def decode_tokens(token_ids):
    try:
        if isinstance(token_ids, list):
            return tokenizer.decode(token_ids)
        ids = [int(x) for x in token_ids.strip().split()]
        return tokenizer.decode(ids)
    except Exception as e:
        return f"Decode error: {e}"

def round_trip(text):
    ids = tokenizer.encode(text)
    decoded = tokenizer.decode(ids)
    return ids, decoded

with gr.Blocks() as demo:
    gr.Markdown("# Telugu BPE Tokenizer")
    gr.Markdown("Byte-level BPE tokenizer trained from scratch (tiktoken-style).")

    with gr.Tab("Encode"):
        text_in = gr.Textbox(label="Input Text", placeholder="వికీపీడియా")
        encode_btn = gr.Button("Encode")
        tokens_out = gr.JSON(label="Token IDs")

        encode_btn.click(
            fn=encode_text,
            inputs=text_in,
            outputs=tokens_out
        )

    with gr.Tab("Decode"):
        tokens_in = gr.Textbox(
            label="Token IDs (space separated)",
            placeholder="224 176 181"
        )
        decode_btn = gr.Button("Decode")
        text_out = gr.Textbox(label="Decoded Text")

        decode_btn.click(
            fn=decode_tokens,
            inputs=tokens_in,
            outputs=text_out
        )

    with gr.Tab("Round Trip Test"):
        rt_in = gr.Textbox(label="Input Text", placeholder="hello ప్రపంచం")
        rt_btn = gr.Button("Encode → Decode")
        rt_tokens = gr.JSON(label="Encoded Tokens")
        rt_text = gr.Textbox(label="Decoded Text")

        rt_btn.click(
            fn=round_trip,
            inputs=rt_in,
            outputs=[rt_tokens, rt_text]
        )

demo.launch()