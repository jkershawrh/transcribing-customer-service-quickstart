"""Contract test stub — implement against contracts/openapi/transcribing-customer-service.yaml."""

from pathlib import Path

import yaml

CONTRACT = (
    Path(__file__).resolve().parents[2]
    / "contracts" / "openapi" / "transcribing-customer-service.yaml"
)


def test_openapi_loads():
    with open(CONTRACT) as handle:
        contract = yaml.safe_load(handle)
    assert contract["openapi"].startswith("3.")
