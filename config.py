from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import SecretStr

class Configurations(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="allow"
        )

    OPENAI_API_KEY: SecretStr
    

settings = Configurations()