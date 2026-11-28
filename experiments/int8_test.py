
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from torchao.quantization import quantize_, Int8WeightOnlyConfig
from app.core.config import settings
from app.document.pdf_processor import PDFProcessor

model_id = settings.MODEL_ID

text = PDFProcessor().process(open("agent.pdf", "rb").read())

tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id, dtype=torch.float32
)

quantize_(model, Int8WeightOnlyConfig(set_inductor_config=False))

prompt = f"Extract the case number, court, petitioner and respondent. Use only this document. Return JSON.\n{text}"

inputs = tokenizer(prompt, return_tensors="pt")

with torch.inference_mode():
    output = model.generate(
        **inputs,
        max_new_tokens=100,
        do_sample=False,
        pad_token_id=tokenizer.eos_token_id
    )

print(tokenizer.decode(
    output[0][inputs["input_ids"].shape[1]:],
    skip_special_tokens=True
))
