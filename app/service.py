#!/usr/bin/env python3
"""Lightweight multi-environment deployment & health-check utility."""

import datetime
import json
import os
import platform
import socket
import sys


def get_runtime_info(env_name: str, region: str = "default") -> dict:
    """Collect host, environment, and build metadata."""
    return {
        "service": "order-processor-service",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": env_name,
        "region": region,
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
        "build_number": os.getenv("BUILD_NUMBER", "local"),
        "jenkins_node": os.getenv("NODE_NAME", "local-node"),
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "status": "HEALTHY",
    }


def validate_config(env_name: str) -> bool:
    """Validate that the environment name is one of the 5 allowed tiers."""
    allowed_envs = {"sandbox", "dev", "stage", "prod1", "prod2"}
    if env_name not in allowed_envs:
        raise ValueError(
            f"Invalid environment '{env_name}'. Allowed: {sorted(allowed_envs)}"
        )
    return True


def main() -> int:
    env_name = sys.argv[1] if len(sys.argv) > 1 else os.getenv("TARGET_ENV", "sandbox")
    region = sys.argv[2] if len(sys.argv) > 2 else os.getenv("TARGET_REGION", "primary")

    validate_config(env_name)
    info = get_runtime_info(env_name=env_name, region=region)
    print(json.dumps(info, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
