
import torch
import gc

from transformers import AutoTokenizer, AutoModelForCausalLM
from torchao.quantization import quantize_, Int8WeightOnlyConfig
from app.core.config import settings
from app.document.pdf_processor import PDFProcessor

model_id = settings.MODEL_ID

text = PDFProcessor().process(
    open("agent.pdf", "rb").read()
)

prompt = f"""
Analyze this legal document.
Extract the case number, court, petitioner,
respondent, judgment date and summary.

Use only document information.
Never invent missing details.

DOCUMENT:
{text}

Return JSON only.
"""

tokenizer = AutoTokenizer.from_pretrained(model_id)

def test_model(quantized=False):

    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        dtype=torch.float32
    )

    if quantized:
        quantize_(
            model,
            Int8WeightOnlyConfig(set_inductor_config=False)
        )

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    with torch.inference_mode():
        output = model.generate(
            **inputs,
            max_new_tokens=250,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    result = tokenizer.decode(
        output[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    del model
    gc.collect()

    return result


print("\n===== FP32 OUTPUT =====")
print(test_model())

print("\n===== INT8 OUTPUT =====")
print(test_model(quantized=True))
