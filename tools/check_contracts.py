"""Validate fixtures/v1 against packages/contracts/schemas/v1, and prove the negative cases fail.

A schema no fixture exercises is unproven. Exit non-zero on any unexpected pass or fail.
Sibling $refs resolve through a registry keyed by each schema's declared $id.
"""
import json
import os
import sys

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMAS = os.path.join(ROOT, "packages", "contracts", "schemas", "v1")
FIXTURES = os.path.join(ROOT, "fixtures", "v1")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def registry():
    reg = Registry()
    for name in sorted(os.listdir(SCHEMAS)):
        if not name.endswith(".json"):
            continue
        doc = load(os.path.join(SCHEMAS, name))
        resource = Resource.from_contents(doc)
        reg = reg.with_resource(doc["$id"], resource)
        reg = reg.with_resource(name, resource)
    return reg


def errors_for(validators, schema_name, instance):
    return list(validators[schema_name].iter_errors(instance))


def build():
    reg = registry()
    out = {}
    for name in sorted(os.listdir(SCHEMAS)):
        if name.endswith(".json"):
            out[name] = Draft202012Validator(load(os.path.join(SCHEMAS, name)), registry=reg)
    return out


def main():
    validators = build()
    valid = load(os.path.join(FIXTURES, "valid.json"))
    invalid = load(os.path.join(FIXTURES, "invalid-payloads.json"))
    failures = 0
    for case in valid["cases"]:
        errs = errors_for(validators, case["schema"], case["payload"])
        if errs:
            failures += 1
            print("FAIL valid   %-28s %s" % (case["name"], errs[0].message[:110]))
    for case in invalid["cases"]:
        if not errors_for(validators, case["schema"], case["payload"]):
            failures += 1
            print("FAIL invalid %-27s accepted but should be rejected" % case["name"])
    total = len(valid["cases"]) + len(invalid["cases"])
    print("%d/%d contract cases as expected" % (total - failures, total))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
