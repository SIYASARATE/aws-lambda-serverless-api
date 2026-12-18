import json
from datetime import datetime, timezone

MODULES = [
    {"module": "01", "title": "AWS Account Setup & Cloud Fundamentals", "status": "Completed"},
    {"module": "02", "title": "AWS IAM & EC2 Web Server", "status": "Completed"},
    {"module": "03", "title": "Amazon S3 Static Website Hosting", "status": "Completed"},
    {"module": "04", "title": "AWS Networking & RDS", "status": "Completed"},
    {"module": "05", "title": "AWS Lambda & Serverless API", "status": "Live"},
]


def build_response(status_code, payload):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        },
        "body": json.dumps(payload, indent=2),
    }


def lambda_handler(event, context):
    if not isinstance(event, dict):
        event = {}

    http_info = (event.get("requestContext") or {}).get("http") or {}
    method = (http_info.get("method") or event.get("httpMethod") or "GET").upper()

    if method == "OPTIONS":
        return build_response(200, {"message": "CORS preflight OK"})

    path = (event.get("rawPath") or event.get("path") or "/").rstrip("/") or "/"
    query = event.get("queryStringParameters") or {}
    action = str(query.get("action", "")).lower()
    name = str(query.get("name", "Visitor")).strip() or "Visitor"
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    if path.endswith("/greet") or action == "greet":
        return build_response(
            200,
            {
                "status": "success",
                "message": f"Hello, {name}! Welcome to Siya Sarate's Serverless API on AWS Lambda.",
                "service": "AWS Lambda + Amazon API Gateway (HTTP API)",
                "timestamp_utc": now_utc,
            },
        )

    if path.endswith("/modules") or action == "modules":
        return build_response(
            200,
            {
                "status": "success",
                "intern": "Siya Sarate",
                "program": "Codemax Cloud & DevOps Internship",
                "total_modules_listed": len(MODULES),
                "modules": MODULES,
                "timestamp_utc": now_utc,
            },
        )

    return build_response(
        200,
        {
            "status": "online",
            "message": "Hello from AWS Lambda! This serverless API is live via Amazon API Gateway.",
            "author": "Siya Sarate",
            "internship": "Codemax Cloud & DevOps Internship - Module 05",
            "method": method,
            "path": path,
            "timestamp_utc": now_utc,
            "try_query_params": [
                "?action=greet&name=Siya",
                "?action=modules",
            ],
        },
    )
