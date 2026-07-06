import sys
from pathlib import Path

import yaml


REQUIRED_TOP_LEVEL = ["apiVersion", "kind", "metadata", "spec"]
REQUIRED_METADATA = ["name", "owner", "description"]
REQUIRED_SPEC = ["version", "image", "protocol", "runtime", "resources", "capabilities"]
REQUIRED_RUNTIME = ["port", "healthPath", "invokePath", "metricsPath"]


def fail(message: str):
    print(f"[agent.yaml invalid] {message}", file=sys.stderr)
    sys.exit(1)


def main():
    path = Path("agent.yaml")
    if not path.exists():
        fail("agent.yaml not found")

    data = yaml.safe_load(path.read_text())

    for key in REQUIRED_TOP_LEVEL:
        if key not in data:
            fail(f"missing top-level field: {key}")

    if data["kind"] != "Agent":
        fail("kind must be Agent")

    for key in REQUIRED_METADATA:
        if key not in data["metadata"]:
            fail(f"missing metadata field: {key}")

    for key in REQUIRED_SPEC:
        if key not in data["spec"]:
            fail(f"missing spec field: {key}")

    for key in REQUIRED_RUNTIME:
        if key not in data["spec"]["runtime"]:
            fail(f"missing runtime field: {key}")

    if data["spec"]["protocol"] not in ["http"]:
        fail("spec.protocol currently only supports http")

    if not isinstance(data["spec"]["capabilities"], list) or not data["spec"]["capabilities"]:
        fail("spec.capabilities must be a non-empty list")

    print("[agent.yaml valid]")


if __name__ == "__main__":
    main()
