from transformers import pipeline


MODELS = [
    "Qwen/Qwen2.5-1.5B-Instruct",
    "Qwen/Qwen2.5-3B-Instruct"
]


def compare_models(prompt):

    for model_id in MODELS:

        print(f"\nTesting model: {model_id}")

        generator = pipeline(
            "text-generation",
            model=model_id,
            device_map="auto"
        )

        result = generator(
            prompt,
            max_new_tokens=200
        )

        print(result[0]["generated_text"])


if __name__ == "__main__":

    compare_models(
        "Explain the purpose of a court judgment in simple terms."
    )