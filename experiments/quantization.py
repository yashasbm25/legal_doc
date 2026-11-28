import torch

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    BitsAndBytesConfig
)


MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"


def load_quantized_model():

    config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_quant_type="nf4"
    )

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_ID
    )

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID,
        quantization_config=config,
        device_map="auto"
    )

    return tokenizer, model


if __name__ == "__main__":

    tokenizer, model = load_quantized_model()

    print("4-bit quantized model loaded successfully.")