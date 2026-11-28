import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = os.getenv(
        "APP_NAME",
        "Legal Document Intelligence"
    )

    MODEL_ID = os.getenv(
        "MODEL_ID",
        "Qwen/Qwen2.5-0.5B-Instruct"
    )

    MAX_FILE_SIZE_MB = int(
        os.getenv("MAX_FILE_SIZE_MB", "20")
    )

    MAX_NEW_TOKENS = int(
        os.getenv("MAX_NEW_TOKENS", "800")
    )


settings = Settings()