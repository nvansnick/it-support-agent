tools_schema = [
    {
        "name": "get_server_health",
        "description": "Checks the current CPU and memory usage of a specific server.",
        "input_schema": {
            "type": "object",
            "properties": {
                "server_id": {"type": "string", "description": "The ID of the server, e.g., 'payment-server-01'"}
            },
            "required": ["server_id"]
        }
    },
    {
        "name": "fetch_recent_logs",
        "description": "Retrieves the most recent log entries from a server to diagnose errors.",
        "input_schema": {
            "type": "object",
            "properties": {
                "server_id": {"type": "string", "description": "The ID of the server."},
                "lines": {"type": "integer", "description": "Number of log lines to fetch."}
            },
            "required": ["server_id"]
        }
    },
    {
        "name": "restart_service",
        "description": "Restarts service on the specified server. Useful for resolving issues like high CPU or memory usage.",
        "input_schema": {
            "type": "object",
            "properties": {
                "server_id": {"type": "string", "description": "The ID of the server to restart."}
            },
            "required": ["server_id"]
        }
    },
    {
        "name": "escalate_to_engineer",
        "description": "Escalates the issue to a human engineer when automated fixes fail or the error is unknown.",
        "input_schema": {
            "type": "object",
            "properties": {
                "summary": {"type": "string", "description": "A brief summary of the issue to be escalated and why you are escalating it."}
            },
            "required": ["summary"]
        }
    }
]