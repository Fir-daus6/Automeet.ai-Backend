from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    API_VERSION: str = "1.0.0"

    CONTACT: dict = {
        "name": "Automeet API",
        "url": "https://yourproject.com",
        "email": "support@yourproject.com",
    }

    ENV: str = "dev"

    ALLOWED_HOSTS: list = ["*"]

    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    
    MEILI_SEARCH_URL: str = ""
    MEILI_SEARCH_API_KEY: str = ""

    CACHE_ENABLED: bool = False

    CACHE_TTL_SHORT: int = 60        # 1 min
    CACHE_TTL_MEDIUM: int = 300      # 5 min
    CACHE_TTL_LONG: int = 3600       # 1 hour

    REDIS_HOST: str = "127.0.0.1"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str = ""

    APP_NAME: str = "Automeet"
    SERVICE_NAME: str = "Automeet"
    SECRET_KEY: str = "change-me-in-env"

    LICENSE_INFO: dict = {"name": "Apache 2.0", "url": "https://www.apache.org/licenses/LICENSE-2.0.html"}
    OPENAPI_TAGS: list = []
    OPENAPI_SERVERS: list = []

    class Config:
        env_file = ".env"
        extra = "ignore"

    @property
    def DATABASE_URL(self):
        return (
            f"mysql+aiomysql://{self.DB_USER}:"
            f"{self.DB_PASSWORD}@{self.DB_HOST}:"
            f"{self.DB_PORT}/{self.DB_NAME}"
        )

    @property
    def LOG_LEVEL(self):
        return "debug" if self.ENV == "dev" else "info"

    @property
    def RELOAD(self):
        return self.ENV == "dev"


settings = Settings()