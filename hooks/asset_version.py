"""Append a content hash to extra_css/extra_javascript URLs so browsers fetch new copies after each deploy."""
import hashlib
from pathlib import Path


def _versioned(path, docs_dir):
    file = Path(docs_dir) / path
    if "?" in path or not file.is_file():
        return path
    digest = hashlib.sha1(file.read_bytes()).hexdigest()[:8]
    return f"{path}?v={digest}"


def on_config(config):
    docs = config["docs_dir"]
    config["extra_css"] = [_versioned(p, docs) for p in config["extra_css"]]
    for i, script in enumerate(config["extra_javascript"]):
        if isinstance(script, str):
            config["extra_javascript"][i] = _versioned(script, docs)
        else:
            script.path = _versioned(script.path, docs)
    return config
