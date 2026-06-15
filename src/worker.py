"""Run a single candidate response in an isolated subprocess.

AI-generated code can crash, loop forever, raise, or print noise. Running it in
a separate process (driven by ``test_runner.py``) lets the rest of the tool stay
alive and lets us enforce a timeout.

Two execution modes are supported, both selected from the JSON payload passed as
the third argument:

* function mode  -> payload is a JSON list of arguments, e.g. ``[[1, 2, 1]]``
  meaning ``entry_point([1, 2, 1])``.
* class-sequence -> payload is a JSON object describing a stateful object, e.g.
  ``{"type": "class_sequence", "constructor": [2],
     "operations": [["put", [1, 1]], ["get", [1]]]}``.
  Used for tasks like ``LRUCache`` where behavior depends on a sequence of calls.

The worker always prints a single JSON line to stdout describing the result.
"""

import importlib.util
import json
import sys
from pathlib import Path


def load_module(response_path):
    """Import a candidate response file as a throwaway module."""
    path = Path(response_path)

    spec = importlib.util.spec_from_file_location("candidate_module", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module from {response_path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_attr(response_path, entry_point):
    """Return the function or class named ``entry_point`` from the response."""
    module = load_module(response_path)
    if not hasattr(module, entry_point):
        raise AttributeError(f"Missing required entry point: {entry_point}")
    return getattr(module, entry_point)


def run_function(response_path, entry_point, args):
    func = load_attr(response_path, entry_point)
    return func(*args)


def run_class_sequence(response_path, entry_point, payload):
    """Instantiate a class and replay a sequence of method calls.

    Returns the list of return values, one per operation, so callers can compare
    the full trace against the expected outputs.
    """
    cls = load_attr(response_path, entry_point)
    constructor_args = payload.get("constructor", [])
    instance = cls(*constructor_args)

    outputs = []
    for op in payload["operations"]:
        method_name, method_args = op[0], op[1]
        method = getattr(instance, method_name)
        outputs.append(method(*method_args))
    return outputs


def main():
    response_path = sys.argv[1]
    entry_point = sys.argv[2]
    payload = json.loads(sys.argv[3])

    try:
        if isinstance(payload, dict) and payload.get("type") == "class_sequence":
            output = run_class_sequence(response_path, entry_point, payload)
        else:
            output = run_function(response_path, entry_point, payload)

        print(json.dumps({
            "status": "passed_execution",
            "output": output,
            "error": None,
        }))

    except Exception as exc:  # noqa: BLE001 - candidate code can raise anything
        print(json.dumps({
            "status": "error",
            "output": None,
            "error": repr(exc),
        }))


if __name__ == "__main__":
    main()
