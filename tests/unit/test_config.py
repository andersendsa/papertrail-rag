import pytest
from src.config import Settings


def test_settings_initialization():
    """Test settings can be initialized."""
    settings = Settings()

    assert settings.app_version == "0.1.0"
    assert settings.debug is True
    assert settings.environment == "development"
    assert settings.service_name == "rag-api"


def test_settings_postgres_defaults():
    """Test PostgreSQL default configuration."""
    settings = Settings()

    assert "postgresql://" in settings.postgres_database_url
    assert settings.postgres_echo_sql is False
    assert settings.postgres_pool_size == 5
    assert settings.postgres_max_overflow == 0


def test_settings_opensearch_defaults():
    """Test OpenSearch default configuration."""
    settings = Settings()

    assert settings.opensearch.host == "http://localhost:9200"
    assert settings.opensearch.index_name == "arxiv-papers"


def test_settings_openai_defaults():
    """Test OpenAI default configuration."""
    settings = Settings()

    assert settings.openai_model == "gpt-4o-mini"
    assert settings.openai_timeout == 300


def test_runtime_config_reports_missing_openai_key():
    """OpenAI provider should fail fast without an API key."""
    settings = Settings(
        provider="openai",
        openai_api_key="",
        jina_api_key="test-jina",
        postgres_database_url="postgresql://user:pass@localhost:5432/db",
        redis={"url": "redis://localhost:6379"},
        langfuse={"enabled": False},
    )

    assert "OPENAI_API_KEY is required when PROVIDER=openai." in settings.validate_runtime_config()


def test_runtime_config_accepts_minimal_openai_setup():
    """A minimal local OpenAI setup should pass validation."""
    settings = Settings(
        provider="openai",
        openai_api_key="test-openai",
        jina_api_key="test-jina",
        postgres_database_url="postgresql://user:pass@localhost:5432/db",
        redis={"url": "redis://localhost:6379"},
        langfuse={"enabled": False},
    )

    assert settings.validate_runtime_config() == []


def test_runtime_config_flags_partial_bedrock_static_credentials():
    """Bedrock static credentials must be provided as a pair."""
    settings = Settings(
        provider="bedrock",
        jina_api_key="test-jina",
        postgres_database_url="postgresql://user:pass@localhost:5432/db",
        redis={"url": "redis://localhost:6379"},
        langfuse={"enabled": False},
        bedrock={"aws_access_key_id": "test-key", "aws_secret_access_key": ""},
    )

    assert (
        "Set both BEDROCK__AWS_ACCESS_KEY_ID and BEDROCK__AWS_SECRET_ACCESS_KEY, or neither when using IAM roles."
        in settings.validate_runtime_config()
    )
