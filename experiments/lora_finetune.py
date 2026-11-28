from transformers import AutoModelForSequenceClassification
from peft import LoraConfig, get_peft_model, TaskType


MODEL_ID = "distilbert-base-uncased"


def create_lora_model():

    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_ID,
        num_labels=3
    )

    lora_config = LoraConfig(
        task_type=TaskType.SEQ_CLS,
        r=8,
        lora_alpha=16,
        lora_dropout=0.1,
        target_modules=["q_lin", "v_lin"]
    )

    model = get_peft_model(
        model,
        lora_config
    )

    model.print_trainable_parameters()

    return model


if __name__ == "__main__":

    model = create_lora_model()

    print("LoRA model initialized.")