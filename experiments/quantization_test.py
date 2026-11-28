
import torch
from transformers import AutoModelForCausalLM
from torchao.quantization import quantize_, Int8WeightOnlyConfig
from app.core.config import settings


def get_size(model):
    total = 0

    for tensor in model.state_dict().values():
        if hasattr(tensor, "__tensor_flatten__"):
            names, _ = tensor.__tensor_flatten__()
            for name in names:
                t = getattr(tensor, name)
                total += t.numel() * t.element_size()
        else:
            total += tensor.numel() * tensor.element_size()

    return total / (1024 ** 2)


model = AutoModelForCausalLM.from_pretrained(
    settings.MODEL_ID,
    dtype=torch.float32
)

fp32_size = get_size(model)
quantize_(model, Int8WeightOnlyConfig(set_inductor_config=False))
int8_size = get_size(model)

print(f"FP32: {fp32_size:.2f} MB")
print(f"INT8: {int8_size:.2f} MB")
print(f"Reduction: {(1 - int8_size / fp32_size) * 100:.2f}%")
