from pydantic_settings import BaseSettings


class Settings(BaseSettings):
	HEADERS: dict = {
		"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
	}

	DEFAULT_URL: str = "https://images-assets.nasa.gov/image/PIA12348/PIA12348~orig.jpg"

	TIMEOUT: int = 15

settings = Settings()