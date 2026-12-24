#!/usr/bin/env python3
"""Compare the tables and config blocks of README.md and docs/ with the source files."""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = (ROOT / "ovos_stt_plugin_sherpa_onnx" / "__init__.py").read_text()
SETUP = (ROOT / "setup.py").read_text()
README = (ROOT / "README.md").read_text()
MODELS = (ROOT / "docs" / "models.md").read_text()
TYPES = (ROOT / "docs" / "model-types.md").read_text()
INDEX = (ROOT / "docs" / "index.md").read_text()

errors = []


def check(ok, what):
    if not ok:
        errors.append(what)


def config_gets(nodes):
    """Return {key: default} for each self.config.get() call in the nodes."""
    found = {}
    for node in nodes:
        for call in ast.walk(node):
            if isinstance(call, ast.Call) and ast.unparse(call.func) == "self.config.get":
                args = [ast.literal_eval(a) for a in call.args]
                found[args[0]] = args[1] if len(args) > 1 else None
    return found


tree = ast.parse(SOURCE)
load = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_load_model")
node = next(n for n in load.body if isinstance(n, ast.If)
            and ast.unparse(n.test) == "model_type == 'transducer'")
chain = node

loaders = {}
while node is not None:
    name = node.test.comparators[0].value
    keys = config_gets(node.body)
    threads = keys.pop("num_threads", None)
    provider = any(isinstance(k, ast.keyword) and k.arg == "provider"
                   for stmt in node.body for k in ast.walk(stmt))
    loaders[name] = (keys, provider, threads)
    node = node.orelse[0] if node.orelse and isinstance(node.orelse[0], ast.If) else None

common = config_gets(n for n in load.body if n is not chain)


def rows(text, heading):
    section = text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    table = [line for line in section.splitlines() if line.startswith("|")][2:]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in table]


def pairs(cell):
    return dict(re.findall(r"`([a-z_]+)`=`([^`]+)`", cell))


# file keys and defaults
documented = {}
for name, keys, provider in rows(TYPES, "File keys and defaults"):
    documented[name.strip("`")] = (pairs(keys), provider == "yes")
check(set(documented) == set(loaders), f"model types differ: {set(documented) ^ set(loaders)}")
for name in set(documented) & set(loaders):
    check(documented[name] == loaders[name][:2],
          f"{name}: docs {documented[name]} != code {loaders[name][:2]}")

# example models against the __main__ configs; the last config of a type wins
main = next(n for n in tree.body if isinstance(n, ast.If) and "__main__" in ast.unparse(n.test))
examples = {}
for stmt in main.body:
    if isinstance(stmt, ast.Assign) and ast.unparse(stmt.targets[0]) == "config":
        config = ast.literal_eval(stmt.value)
        examples[config["model_type"]] = config
listed = set()
for name, model, keys in rows(TYPES, "Example models"):
    name = name.strip("`")
    listed.add(name)
    want = {k: v for k, v in examples[name].items() if k not in ("lang", "model", "model_type")}
    defaults = loaders[name][0]
    want = {k: v for k, v in want.items() if defaults[k] != v}
    check(model.strip("`") == examples[name]["model"], f"{name}: model differs from __main__")
    check(pairs(keys) == want, f"{name}: keys {pairs(keys)} != {want}")
check(listed == set(examples), f"example rows differ from __main__: {listed ^ set(examples)}")

# common keys of the README
readme_keys = {r[0].strip("`"): r[1].strip("`") for r in rows(README, "Configuration")}
want = {k: "none" if v is None else str(v) for k, v in common.items()}
want["num_threads"] = str(loaders["qwen3-asr"][2])
check(readme_keys == want, f"README key table {readme_keys} != {want}")

# every JSON and Python config block uses keys that the loader reads
entry = re.search(r"PLUGIN_ENTRY_POINT = '([\w-]+) = ", SETUP).group(1)
blocks = 0
for path in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
    text = path.read_text()
    configs = [json.loads(b) for b in re.findall(r"```json\n(.*?)```", text, re.S)]
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        configs += [ast.literal_eval(k.value) for k in ast.walk(ast.parse(block))
                    if isinstance(k, ast.keyword) and k.arg == "config"]
    for config in configs:
        blocks += 1
        if "stt" in config:
            check(config["stt"]["module"] == entry, f"{path.name}: module name differs")
            config = config["stt"][entry]
        name = config.get("model_type", common["model_type"])
        check(name in loaders, f"{path.name}: unknown model_type {name}")
        if name in loaders:
            known = set(common) | set(loaders[name][0])
            if loaders[name][2] is not None:
                known.add("num_threads")
            check(set(config) <= known, f"{path.name}: keys not read: {set(config) - known}")

# download URL, pinned revision, extra and index
url = re.search(r'DOWNLOAD_URL = "([^"]+)"', SOURCE).group(1).replace("{model_id}", "<model>")
check(url in MODELS, "download URL differs")
revision = re.search(r'revision = "([0-9a-f]{40})"', SOURCE).group(1)
check(revision in MODELS, "Qwen3-ASR revision differs")
check('extras_require={"hub":' in SETUP and "[hub]" in MODELS, "hub extra differs")
pages = {p.name for p in (ROOT / "docs").glob("*.md")} - {"index.md"}
check(set(re.findall(r"\]\(([\w-]+\.md)\)", INDEX)) == pages, "index table differs from docs/")

print(f"compared {len(loaders)} model types, {len(listed)} example rows, "
      f"{len(readme_keys)} README keys, {blocks} config blocks, {len(pages)} pages")
for error in errors:
    print("FAIL", error)
sys.exit(1 if errors else 0)
