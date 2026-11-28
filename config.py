from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Later files override earlier ones: .env holds dummy defaults,
    # .env.local (gitignored) holds real local values. Real environment
    # variables injected by the platform at deployment override both.
    model_config = SettingsConfigDict(
        env_file=(".env", ".env.local"),
        extra="ignore",
    )

    OPENAI_API_KEY: str


settings = Settings()
