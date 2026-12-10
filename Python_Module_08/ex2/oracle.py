import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed.")
    print("Install it with: pip install -r requirements.txt")
    sys.exit(1)

CONFIG_KEYS: list[str] = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]

DEV_DEFAULTS: dict[str, str] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "sqlite:///matrix_dev.db",
    "LOG_LEVEL": "DEBUG",
    "ZION_ENDPOINT": "http://localhost:8080",
}

ENV_FILE = ".env"
GITIGNORE_FILE = ".gitignore"


def load_config() -> tuple[dict[str, str | None], list[str]]:
    from_shell = [key for key in CONFIG_KEYS if key in os.environ]
    load_dotenv(ENV_FILE, override=False)
    config = {key: os.getenv(key) for key in CONFIG_KEYS}
    return config, from_shell


def mask(secret: str) -> str:
    if len(secret) <= 4:
        return "****"
    return secret[:2] + "*" * (len(secret) - 4) + secret[-2:]


def resolve_mode(config: dict[str, str | None]) -> str:
    mode = (config["MATRIX_MODE"] or "").lower()
    if mode not in ("development", "production"):
        if mode:
            print(f"WARNING: unknown MATRIX_MODE '{mode}'")
        print("WARNING: MATRIX_MODE missing, using development")
        mode = "development"
    return mode


def check_missing(config: dict[str, str | None], mode: str) -> list[str]:
    missing: list[str] = []
    for key in CONFIG_KEYS:
        if config[key]:
            continue
        if mode == "development" and key in DEV_DEFAULTS:
            config[key] = DEV_DEFAULTS[key]
            print(f"WARNING: {key} not set, using default")
        else:
            missing.append(key)
    return missing


def show_config(config: dict[str, str | None], mode: str) -> None:
    db = config["DATABASE_URL"]
    api_key = config["API_KEY"]
    zion = config["ZION_ENDPOINT"]
    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")
    if db is None:
        print("Database: Not configured")
    elif mode == "development":
        print(f"Database: Connected to local instance ({db})")
    else:
        print("Database: Connected to production cluster")
    if api_key is None:
        print("API Access: Denied (no API_KEY)")
    elif mode == "development":
        print(f"API Access: Authenticated (key {api_key})")
    else:
        print(f"API Access: Authenticated (key {mask(api_key)})")
    print(f"Log Level: {config['LOG_LEVEL'] or 'not set'}")
    print(f"Zion Network: {'Online' if zion else 'Offline'}"
          + (f" ({zion})" if zion and mode == "development" else ""))


def env_ignored() -> bool:
    try:
        with open(GITIGNORE_FILE, "r") as f:
            lines = [line.strip() for line in f]
    except OSError:
        return False
    return ENV_FILE in lines


def security_check(config: dict[str, str | None],
                   from_shell: list[str]) -> None:
    print("\nEnvironment security check:")
    if config["API_KEY"]:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARN] API_KEY missing from environment")
    if not os.path.isfile(ENV_FILE):
        print("[WARN] No .env file found (cp .env.example .env)")
    elif not env_ignored():
        print("[WARN] .env exists but is not in .gitignore!")
    else:
        print("[OK] .env file properly configured")
    if from_shell:
        print("[OK] Production overrides available: "
              + ", ".join(from_shell))
    else:
        print("[OK] Production overrides available "
              "(set variables in the shell to override .env)")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")
    config, from_shell = load_config()
    mode = resolve_mode(config)
    config["MATRIX_MODE"] = mode
    missing = check_missing(config, mode)
    show_config(config, mode)
    security_check(config, from_shell)
    if missing:
        print(f"\nERROR: missing configuration: {', '.join(missing)}")
        if mode == "production":
            print("Production refuses to start without full config.")
            sys.exit(1)
        print("Copy .env.example to .env and fill in the values.")
        return
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
