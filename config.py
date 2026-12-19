import os
from dotenv import load_dotenv

load_dotenv()

# Discord Bot Configuration
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "your_discord_bot_token_here")
CLIENT_ID = os.getenv("CLIENT_ID", "your_discord_client_id_here")
GUILD_ID = os.getenv("GUILD_ID", "your_discord_guild_id_here")

OWNER_IDS = [
    int(user_id.strip())
    for user_id in os.getenv("OWNER_IDS", "").split(",")
    if user_id.strip().isdigit()
]

# Bot Runtime Configuration
NODE_ENV = os.getenv("NODE_ENV", "production")
LOG_LEVEL = os.getenv("LOG_LEVEL", "warn")
LOG_TO_FILE = os.getenv("LOG_TO_FILE", "false").lower() == "true"
SENTRY_DSN = os.getenv("SENTRY_DSN", "")

# Web/API Configuration
PORT = int(os.getenv("PORT", 3000))
WEB_HOST = os.getenv("WEB_HOST", "0.0.0.0")
PORT_RETRY_ATTEMPTS = int(os.getenv("PORT_RETRY_ATTEMPTS", 5))
CORS_ORIGIN = os.getenv("CORS_ORIGIN", "*")

# PostgreSQL Configuration
POSTGRES_URL = os.getenv(
    "POSTGRES_URL",
    "postgresql://postgres:yourpassword@localhost:5432/titanbot"
)

POSTGRES_SSL = os.getenv("POSTGRES_SSL", "")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5432))
POSTGRES_DB = os.getenv("POSTGRES_DB", "titanbot")
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "yourpassword")

# PostgreSQL Pool/Timeout Settings
POSTGRES_MAX_CONNECTIONS = int(os.getenv("POSTGRES_MAX_CONNECTIONS", 20))
POSTGRES_MIN_CONNECTIONS = int(os.getenv("POSTGRES_MIN_CONNECTIONS", 2))
POSTGRES_CONNECTION_TIMEOUT = int(os.getenv("POSTGRES_CONNECTION_TIMEOUT", 10000))
POSTGRES_IDLE_TIMEOUT = int(os.getenv("POSTGRES_IDLE_TIMEOUT", 30000))
POSTGRES_RETRIES = int(os.getenv("POSTGRES_RETRIES", 3))
POSTGRES_BACKOFF_BASE = int(os.getenv("POSTGRES_BACKOFF_BASE", 100))
POSTGRES_BACKOFF_MULTIPLIER = int(os.getenv("POSTGRES_BACKOFF_MULTIPLIER", 2))

# Migration & Schema Settings
AUTO_MIGRATE = os.getenv("AUTO_MIGRATE", "true").lower() == "true"
POSTGRES_MIGRATION_TABLE = os.getenv(
    "POSTGRES_MIGRATION_TABLE", "schema_migrations"
)
SCHEMA_VERSION = int(os.getenv("SCHEMA_VERSION", 1))
SCHEMA_VERSION_LABEL = os.getenv("SCHEMA_VERSION_LABEL", "baseline-v1")

# Backup/Restore Settings
BACKUP_DIR = os.getenv("BACKUP_DIR", "./backups")
BACKUP_RETENTION_DAYS = int(os.getenv("BACKUP_RETENTION_DAYS", 14))
POSTGRES_RESTORE_URL = os.getenv("POSTGRES_RESTORE_URL", "")

# Music (Lavalink + Riffy)
LAVALINK_SEARCH_PLATFORM = os.getenv("LAVALINK_SEARCH_PLATFORM", "ytmsearch")
LAVALINK_REST_VERSION = os.getenv("LAVALINK_REST_VERSION", "v4")

LAVALINK_NODES_FILE = os.getenv("LAVALINK_NODES_FILE", "lavalink/nodes.json")

# Optional Lavalink Configuration
LAVALINK_NODES = os.getenv("LAVALINK_NODES", "")
LAVALINK_HOST = os.getenv("LAVALINK_HOST", "localhost")
LAVALINK_PORT = int(os.getenv("LAVALINK_PORT", 2333))
LAVALINK_PASSWORD = os.getenv("LAVALINK_PASSWORD", "youshallnotpass")
LAVALINK_SECURE = os.getenv("LAVALINK_SECURE", "false").lower() == "true"
LAVALINK_NAME = os.getenv("LAVALINK_NAME", "Main")

# Optional Feature/API Keys
TMDB_API_KEY = os.getenv("TMDB_API_KEY", "")


# Configuration Validation
def validate_config():
    if DISCORD_TOKEN == "your_discord_bot_token_here":
        raise ValueError("Please configure your Discord bot token!")

    if CLIENT_ID == "your_discord_client_id_here":
        raise ValueError("Please configure your Discord client ID!")

    print("Configuration loaded successfully!")


if __name__ == "__main__":
    validate_config()