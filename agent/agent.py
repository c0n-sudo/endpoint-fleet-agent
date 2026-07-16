import platform
import json

import requests

from .collectors.windows_collector import WindowsCollector
from .collectors.linux_collector import LinuxCollector


def get_collector():
    system = platform.system()
    if system == "Windows":
        return WindowsCollector()
    elif system == "Linux":
        return LinuxCollector()
    else:
        raise NotImplementedError(f"Keine Collector-Implementierung fur {system}")


def load_config():
    with open("agent/config.json") as f:
        return json.load(f)


def send_report(report, config):
    try:
        response = requests.post(config["api_url"], json=report, timeout=5)
        response.raise_for_status()
        print(f"Erfolgreich gesendet: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Fehler beim Senden: {e}")


if __name__ == "__main__":
    config = load_config()
    collector = get_collector()
    report = collector.collect()
    report["device_id"] = config["device_id"]
    print(json.dumps(report, indent=2))
    send_report(report, config)