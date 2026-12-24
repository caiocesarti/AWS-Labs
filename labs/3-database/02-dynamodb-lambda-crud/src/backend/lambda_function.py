"""Serverless REST API backend for product CRUD operations on Amazon DynamoDB."""

from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from typing import Any

import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))

TABLE_NAME = os.environ.get("TABLE_NAME", "ProductsTable")
ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "https://example.com")

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)


def convert_decimals(obj: Any) -> Any:
    """Recursively convert DynamoDB Decimal values into JSON-serializable floats."""
    if isinstance(obj, Decimal):
        return float(obj)
    if isinstance(obj, dict):
        return {k: convert_decimals(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [convert_decimals(v) for v in obj]
    return obj


def respond(status_code: int, body: dict[str, Any]) -> dict[str, Any]:
    """Build a standardized API Gateway HTTP API response."""
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
            "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type,Authorization",
        },
        "body": json.dumps(convert_decimals(body), ensure_ascii=False),
    }


def _parse_body(event: dict[str, Any]) -> dict[str, Any] | None:
    try:
        payload = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return None
    return payload if isinstance(payload, dict) else None


def _list_products() -> dict[str, Any]:
    items: list[dict[str, Any]] = []
    scan_kwargs: dict[str, Any] = {"Limit": 100}

    while True:
        response = table.scan(**scan_kwargs)
        items.extend(response.get("Items", []))
        last_key = response.get("LastEvaluatedKey")
        if not last_key:
            break
        scan_kwargs["ExclusiveStartKey"] = last_key

    return respond(200, {"produtos": items})


def _create_product(event: dict[str, Any]) -> dict[str, Any]:
    body = _parse_body(event)
    if body is None:
        return respond(400, {"erro": "Payload JSON inválido"})

    for field in ("id", "nome", "preco", "quantidade"):
        if field not in body or body[field] in ("", None):
            return respond(400, {"erro": f"Campo obrigatório ausente: {field}"})

    try:
        preco = Decimal(str(body["preco"]))
        quantidade = int(body["quantidade"])
    except (InvalidOperation, ValueError, TypeError):
        return respond(400, {"erro": "Campos preco/quantidade inválidos"})

    item = {
        "id": str(body["id"]).strip(),
        "nome": str(body["nome"]).strip(),
        "preco": preco,
        "quantidade": quantidade,
        "data_criacao": datetime.now(timezone.utc).isoformat(),
    }

    try:
        table.put_item(
            Item=item,
            ConditionExpression="attribute_not_exists(id)",
        )
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return respond(409, {"erro": f"ID {item['id']} já existe"})
        raise

    return respond(201, {"mensagem": "Produto criado", "dados": item})


def _update_product(product_id: str, event: dict[str, Any]) -> dict[str, Any]:
    body = _parse_body(event)
    if body is None:
        return respond(400, {"erro": "Payload JSON inválido"})

    updates: list[str] = []
    attr_names: dict[str, str] = {}
    attr_values: dict[str, Any] = {}

    try:
        for key in ("nome", "preco", "quantidade"):
            if key in body and body[key] is not None:
                updates.append(f"#{key} = :{key}")
                attr_names[f"#{key}"] = key
                if key == "preco":
                    attr_values[f":{key}"] = Decimal(str(body[key]))
                elif key == "quantidade":
                    attr_values[f":{key}"] = int(body[key])
                else:
                    attr_values[f":{key}"] = str(body[key]).strip()
    except (InvalidOperation, ValueError, TypeError):
        return respond(400, {"erro": "Valores inválidos para atualização"})

    if not updates:
        return respond(400, {"erro": "Nenhum campo válido para atualizar"})

    try:
        response = table.update_item(
            Key={"id": product_id},
            UpdateExpression="SET " + ", ".join(updates),
            ExpressionAttributeNames=attr_names,
            ExpressionAttributeValues=attr_values,
            ConditionExpression="attribute_exists(id)",
            ReturnValues="ALL_NEW",
        )
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return respond(404, {"erro": "Produto não encontrado"})
        raise

    return respond(200, response["Attributes"])


def lambda_handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Entry point for API Gateway HTTP API v2 proxy integration."""
    http_method = event.get("requestContext", {}).get("http", {}).get("method", "")
    stage = event.get("requestContext", {}).get("stage", "")
    raw_path = event.get("rawPath", "")
    path = raw_path.removeprefix(f"/{stage}") if stage else raw_path
    path_params = event.get("pathParameters") or {}

    if http_method == "OPTIONS":
        return respond(200, {})

    try:
        if http_method == "POST" and path == "/produtos":
            return _create_product(event)

        if http_method == "GET" and path == "/produtos":
            return _list_products()

        if path.startswith("/produtos/") and "id" in path_params:
            product_id = str(path_params["id"]).strip()

            if http_method == "GET":
                resp = table.get_item(Key={"id": product_id})
                if "Item" not in resp:
                    return respond(404, {"erro": "Produto não encontrado"})
                return respond(200, resp["Item"])

            if http_method == "PUT":
                return _update_product(product_id, event)

            if http_method == "DELETE":
                table.delete_item(Key={"id": product_id})
                return respond(200, {"mensagem": "Produto excluído"})

        return respond(400, {"erro": "Método ou rota não suportada"})

    except ClientError:
        logger.exception("DynamoDB operation failed")
        return respond(500, {"erro": "Erro interno ao acessar o banco de dados"})
