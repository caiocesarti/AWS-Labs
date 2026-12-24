"""Serverless number guessing game backend for API Gateway + AWS Lambda."""

from __future__ import annotations

import json
import os
import secrets
from typing import Any

ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "https://example.com")


def _response(status_code: int, payload: dict[str, Any]) -> dict[str, Any]:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
        },
        "body": json.dumps(payload, ensure_ascii=False),
    }


def lambda_handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Validate the player's guess (1-10) and compare against a random target."""
    params = event.get("queryStringParameters") or {}
    raw_guess = params.get("palpite")

    try:
        palpite = int(raw_guess)
    except (TypeError, ValueError):
        return _response(400, {"resultado": "Informe um número inteiro entre 1 e 10."})

    if not 1 <= palpite <= 10:
        return _response(400, {"resultado": "O palpite deve estar entre 1 e 10."})

    numero_secreto = secrets.randbelow(10) + 1

    if palpite == numero_secreto:
        resposta = f"Parabéns! Você acertou o número {numero_secreto}!"
    elif abs(palpite - numero_secreto) == 1:
        resposta = f"Quase! O número era {numero_secreto}. Tente novamente!"
    else:
        resposta = f"Incorreto, o número era {numero_secreto}. Tente novamente!"

    return _response(200, {"resultado": resposta})
