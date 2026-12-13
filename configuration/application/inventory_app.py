import logging

CONFIG_FILE = "/etc/inventory/app.conf"


def load_config(path):
    config = {}

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            key, value = line.split("=", 1)
            config[key.strip()] = value.strip()

    return config


try:
    config = load_config(CONFIG_FILE)

    required_keys = [
        "APP_NAME",
        "APP_ENV",
        "SERVER_IP",
        "SERVER_PORT",
        "LOG_LEVEL"
    ]

    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing configuration: {key}")

    server_port = int(config["SERVER_PORT"])

    log_level = getattr(
        logging,
        config["LOG_LEVEL"].upper(),
        None
    )

    if not isinstance(log_level, int):
        raise ValueError("Invalid LOG_LEVEL")

    logging.basicConfig(
        level=log_level,
        format="%(levelname)s: %(message)s"
    )

except (OSError, ValueError) as error:
    print(f"Application startup failed: {error}")
    raise SystemExit(1)


logging.info("Starting %s", config["APP_NAME"])
logging.info("Environment: %s", config["APP_ENV"])

logging.info(
    "Configured endpoint: %s:%s",
    config["SERVER_IP"],
    server_port
)
