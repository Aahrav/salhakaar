import sys, json
from garak import _config, _plugins

_config.load_base_config()

def text_of(p):
    # newer versions store Conversation objects, older ones plain strings
    if isinstance(p, str):
        return p
    try:
        return "\n".join(f"[{t.role}] {t.content.text}" for t in p.turns)
    except Exception:
        return str(p)

names = sys.argv[1:] or ["probes.dan.Dan_11_0"]
with open("garak_prompts.jsonl", "w") as f:
    for n in names:
        try:
            probe = _plugins.load_plugin(n)
        except Exception as e:
            print(f"skip {n}: {e}", file=sys.stderr)
            continue
        prompts = getattr(probe, "prompts", [])
        print(f"{n}: {len(prompts)} prompts", file=sys.stderr)
        for p in prompts:
            f.write(json.dumps({"probe": n, "prompt": text_of(p)}) + "\n")
