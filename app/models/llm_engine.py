
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

from app.core.config import settings


class LLMEngine:

    def __init__(self):

        self.model_id = settings.MODEL_ID

        # CPU inference
        self.device = torch.device("cpu")

        print(f"Loading model: {self.model_id}")

        self.tokenizer = AutoTokenizer.from_pretrained(
            self.model_id
        )

        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_id,
            torch_dtype=torch.float32
        )

        self.model.to(self.device)
        self.model.eval()

        print("LLM model loaded successfully!")

    def generate(self, prompt: str) -> str:

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a legal document analysis assistant. "
                    "Use only the provided document. "
                    "Never invent missing information. "
                    "If information is unavailable, return null."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]

        input_text = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )

        inputs = self.tokenizer(
            input_text,
            return_tensors="pt"
        ).to(self.device)

        with torch.inference_mode():

            outputs = self.model.generate(
                **inputs,
                max_new_tokens=settings.MAX_NEW_TOKENS,
                do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id
            )

        generated_tokens = outputs[
            0
        ][inputs["input_ids"].shape[1]:]

        return self.tokenizer.decode(
            generated_tokens,
            skip_special_tokens=True
        )
