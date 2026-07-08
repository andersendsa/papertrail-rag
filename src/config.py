import os
from pathlib import Path
from typing import List, Literal, Optional

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).parent.parent
ENV_FILE_PATH = PROJECT_ROOT / ".env"
PLACEHOLDER_MARKERS = (
    "replace-with-",
    "your_",
    "changeme",
    "<",
    "...",
)


class BaseConfigSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        extra="ignore",
        frozen=True,
        env_nested_delimiter="__",
        case_sensitive=False,
    )


class ArxivSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="ARXIV__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    base_url: str = "https://export.arxiv.org/api/query"
    pdf_cache_dir: str = "./data/arxiv_pdfs"
    rate_limit_delay: float = 3.0
    timeout_seconds: int = 60
    max_results: int = 15
    search_category: str = "cs.AI"
    download_max_retries: int = 3
    download_retry_delay_base: float = 5.0
    max_concurrent_downloads: int = 5
    max_concurrent_parsing: int = 1

    namespaces: dict = {
        "atom": "http://www.w3.org/2005/Atom",
        "opensearch": "http://a9.com/-/spec/opensearch/1.1/",
        "arxiv": "http://arxiv.org/schemas/atom",
    }

    @field_validator("pdf_cache_dir")
    @classmethod
    def validate_cache_dir(cls, v: str) -> str:
        os.makedirs(v, exist_ok=True)
        return v


class PDFParserSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="PDF_PARSER__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    max_pages: int = 30
    max_file_size_mb: int = 20
    do_ocr: bool = False
    do_table_structure: bool = True


class ChunkingSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="CHUNKING__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    chunk_size: int = 600  # Target words per chunk
    overlap_size: int = 100  # Words to overlap between chunks
    min_chunk_size: int = 100  # Minimum words for a valid chunk
    section_based: bool = True  # Use section-based chunking when available


class OpenSearchSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="OPENSEARCH__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    host: str = "http://localhost:9200"
    index_name: str = "arxiv-papers"
    chunk_index_suffix: str = "chunks"  # Creates single hybrid index: {index_name}-{suffix}
    max_text_size: int = 1000000

    # Vector search settings
    vector_dimension: int = 1024  # Jina embeddings dimension
    vector_space_type: str = "cosinesimil"  # cosinesimil, l2, innerproduct

    # Hybrid search settings
    rrf_pipeline_name: str = "hybrid-rrf-pipeline"
    hybrid_search_size_multiplier: int = 2  # Get k*multiplier for better recall


class LangfuseSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="LANGFUSE__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    public_key: str = ""
    secret_key: str = ""
    host: str = "https://us.cloud.langfuse.com"
    enabled: bool = True
    flush_at: int = 15  # Number of events before flushing
    flush_interval: float = 1.0  # Seconds between flushes
    max_retries: int = 3
    timeout: int = 30
    debug: bool = False


class RedisSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="REDIS__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    url: str = "redis://localhost:6379"
    ttl_hours: int = 6


class TelegramSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="TELEGRAM__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    bot_token: str = ""
    enabled: bool = False


class MCPSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="MCP__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    enabled: bool = True
    path: str = "/mcp"


class BedrockSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="BEDROCK__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    aws_access_key_id: str = ""
    aws_secret_access_key: SecretStr = SecretStr("")
    aws_region: str = "us-east-1"
    model_id: str = "meta.llama3-1-70b-instruct-v1:0"
    guardrail_id: str = ""
    guardrail_version: str = "DRAFT"


class LogfireSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="LOGFIRE__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    enabled: bool = True
    token: str = ""
    service_name: str = "arxiv-rag"
    environment: str = "development"
    # "if-token-present" | "true" | "false"
    send_to_logfire: str = "if-token-present"


class Settings(BaseConfigSettings):
    app_version: str = "0.1.0"
    debug: bool = True
    environment: Literal["development", "staging", "production"] = "development"
    service_name: str = "rag-api"

    postgres_database_url: str = "postgresql://rag_user:rag_password@localhost:5432/rag_db"
    postgres_echo_sql: bool = False
    postgres_pool_size: int = 5
    postgres_max_overflow: int = 0

    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_timeout: int = 300

    # LLM provider: "openai" or "bedrock"
    provider: str = "openai"

    # Jina AI embeddings configuration
    jina_api_key: str = ""

    arxiv: ArxivSettings = Field(default_factory=ArxivSettings)
    pdf_parser: PDFParserSettings = Field(default_factory=PDFParserSettings)
    chunking: ChunkingSettings = Field(default_factory=ChunkingSettings)
    opensearch: OpenSearchSettings = Field(default_factory=OpenSearchSettings)
    langfuse: LangfuseSettings = Field(default_factory=LangfuseSettings)
    redis: RedisSettings = Field(default_factory=RedisSettings)
    telegram: TelegramSettings = Field(default_factory=TelegramSettings)
    mcp: MCPSettings = Field(default_factory=MCPSettings)
    logfire: LogfireSettings = Field(default_factory=LogfireSettings)
    bedrock: BedrockSettings = Field(default_factory=BedrockSettings)

    @field_validator("postgres_database_url")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        if not (v.startswith("postgresql://") or v.startswith("postgresql+psycopg2://")):
            raise ValueError("Database URL must start with 'postgresql://' or 'postgresql+psycopg2://'")
        return v

    def validate_runtime_config(self) -> List[str]:
        """Return actionable configuration problems for enabled runtime services."""
        errors: List[str] = []

        def missing(name: str, value: Optional[str]) -> bool:
            normalized = (value or "").strip()
            return not normalized or any(marker in normalized.lower() for marker in PLACEHOLDER_MARKERS)

        if self.provider not in {"openai", "bedrock"}:
            errors.append("PROVIDER must be either 'openai' or 'bedrock'.")

        if self.provider == "openai" and missing("OPENAI_API_KEY", self.openai_api_key):
            errors.append("OPENAI_API_KEY is required when PROVIDER=openai.")

        if self.provider == "bedrock":
            if missing("BEDROCK__AWS_REGION", self.bedrock.aws_region):
                errors.append("BEDROCK__AWS_REGION is required when PROVIDER=bedrock.")
            if missing("BEDROCK__MODEL_ID", self.bedrock.model_id):
                errors.append("BEDROCK__MODEL_ID is required when PROVIDER=bedrock.")
            has_static_key = bool(self.bedrock.aws_access_key_id.strip())
            has_static_secret = bool(self.bedrock.aws_secret_access_key.get_secret_value().strip())
            if has_static_key != has_static_secret:
                errors.append(
                    "Set both BEDROCK__AWS_ACCESS_KEY_ID and BEDROCK__AWS_SECRET_ACCESS_KEY, or neither when using IAM roles."
                )

        if missing("JINA_API_KEY", self.jina_api_key):
            errors.append("JINA_API_KEY is required for embeddings and hybrid search.")

        if missing("POSTGRES_DATABASE_URL", self.postgres_database_url):
            errors.append("POSTGRES_DATABASE_URL must be set to a real PostgreSQL connection string.")

        if missing("REDIS__URL", self.redis.url):
            errors.append("REDIS__URL must be set to a real Redis connection string.")

        if self.langfuse.enabled:
            if missing("LANGFUSE__PUBLIC_KEY", self.langfuse.public_key):
                errors.append("LANGFUSE__PUBLIC_KEY is required when LANGFUSE__ENABLED=true.")
            if missing("LANGFUSE__SECRET_KEY", self.langfuse.secret_key):
                errors.append("LANGFUSE__SECRET_KEY is required when LANGFUSE__ENABLED=true.")

        if self.telegram.enabled and missing("TELEGRAM__BOT_TOKEN", self.telegram.bot_token):
            errors.append("TELEGRAM__BOT_TOKEN is required when TELEGRAM__ENABLED=true.")

        return errors


def get_settings() -> Settings:
    return Settings()
