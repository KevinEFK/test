import configparser
import time
from pathlib import Path

import requests

CONFIG_PATH = Path(__file__).parent / "config.ini"


def load_config():
    config = configparser.ConfigParser()
    config.read(CONFIG_PATH)
    interval = config.getint("settings", "check_interval", fallback=60)
    webhook_url = config.get("settings", "webhook_url", fallback=None)
    services = dict(config.items("services")) if config.has_section("services") else {}
    return interval, webhook_url, services


def is_up(url):
    try:
        response = requests.get(url, timeout=10)
        return response.ok
    except requests.RequestException:
        return False


def notify(webhook_url, message):
    if not webhook_url:
        print(f"[notification] {message}")
        return
    try:
        requests.post(webhook_url, json={"text": message, "content": message}, timeout=10)
    except requests.RequestException as exc:
        print(f"Échec de l'envoi de la notification: {exc}")


def main():
    interval, webhook_url, services = load_config()
    if not services:
        print(f"Aucun service configuré. Copiez config.example.ini vers config.ini et ajoutez vos services.")
        return

    status = {name: True for name in services}

    print(f"Surveillance de {len(services)} service(s) toutes les {interval}s...")
    while True:
        for name, url in services.items():
            up = is_up(url)
            if up != status[name]:
                if up:
                    notify(webhook_url, f"✅ {name} ({url}) est de nouveau disponible.")
                else:
                    notify(webhook_url, f"🔴 {name} ({url}) est down !")
                status[name] = up
        time.sleep(interval)


if __name__ == "__main__":
    main()
