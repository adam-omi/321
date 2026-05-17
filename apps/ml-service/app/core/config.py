from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    log_level: str = "INFO"
    model_name: str = "ViT-B-32"
    pretrained_name: str = "laion2b_s34b_b79k"
    catboost_model_path: str = "app/artifacts/catboost_valuation.cbm"
    load_models_on_startup: bool = True

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
