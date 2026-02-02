from __future__ import annotations

import argparse
import json
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path


def load_email_config(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def send_report(config: dict, report_path: Path) -> None:
    password_env = config.get("password_env", "VEILLE_SMTP_PASSWORD")
    password = os.environ.get(password_env)
    if not password:
        raise RuntimeError(f"Mot de passe SMTP manquant dans la variable {password_env}.")

    message = EmailMessage()
    message["Subject"] = config.get("subject", "Veille institutionnelle")
    message["From"] = config["from_address"]
    message["To"] = ", ".join(config["to_addresses"])
    message.set_content(report_path.read_text(encoding="utf-8"))

    smtp_host = config["smtp_host"]
    smtp_port = int(config.get("smtp_port", 587))
    use_tls = bool(config.get("use_tls", True))

    if use_tls:
        server = smtplib.SMTP(smtp_host, smtp_port)
        server.starttls()
    else:
        server = smtplib.SMTP(smtp_host, smtp_port)

    try:
        server.login(config["username"], password)
        server.send_message(message)
    finally:
        server.quit()


def main() -> None:
    parser = argparse.ArgumentParser(description="Envoi du rapport de veille par email")
    parser.add_argument("--config", required=True, help="Chemin du fichier JSON d'email")
    parser.add_argument("--report", required=True, help="Chemin du rapport markdown")
    args = parser.parse_args()

    config = load_email_config(Path(args.config))
    send_report(config, Path(args.report))


if __name__ == "__main__":
    main()
