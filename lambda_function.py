import json


def calculate(a: float, b: float, op: str) -> float:
    """
    TODO (Step 1): Implement arithmetic operations:
    - "add" -> a + b
    - "sub" or "subtract" -> a - b
    - "mul" or "multiply" -> a * b
    - "div" or "divide" -> a / b (raise ValueError("Cannot divide by zero") if b == 0)
    Raise ValueError(f"Unsupported operation: {op}") for unknown operations.
    """
    if op == "add":
        return a + b
    if op in ("sub", "subtract"):
        return a - b
    if op in ("mul", "multiply"):
        return a * b
    if op in ("div", "divide"):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def lambda_handler(event, context):
    """
    Parse AWS API Gateway proxy events and return:
    {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"a": a, "b": b, "op": op, "result": result}),
    }
    Support:
    1) GET query string parameters: event.get("queryStringParameters") -> {a, b, op}
    2) POST JSON body: event.get("body") -> JSON string with {a, b, op}
    3) GET path parameters: event.get("pathParameters") -> {op, a, b}
    Return statusCode 400 with {"error": "..."} JSON on missing/invalid inputs or ValueError.
    """
    try:
        if event.get("body") is not None:
            params = json.loads(event["body"])
        else:
            params = event.get("queryStringParameters") or event.get("pathParameters") or {}
        a = float(params["a"])
        b = float(params["b"])
        op = params["op"]
        result = calculate(a, b, op)
        return {"statusCode": 200, "headers": {"Content-Type": "application/json"}, "body": json.dumps({"a": a, "b": b, "op": op, "result": result})}
    except (KeyError, TypeError, ValueError) as exc:
        return {"statusCode": 400, "headers": {"Content-Type": "application/json"}, "body": json.dumps({"error": str(exc)})}
