# The product on the command line: one note in, one meeting plan out.
#
#   python Prototype/coach.py my_note.txt        reads the note from a file
#   python Prototype/coach.py                    paste the note, then Ctrl+Z Enter (Windows) or Ctrl+D
#
# Needs OPENROUTER_API_KEY in the environment. Nothing is logged or saved by this script;
# the note itself is sent to the language model through OpenRouter.

import contextlib, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """The regulation extracts and the search come from the notebook, so there is only one copy of them."""
    nb = json.load(open(os.path.join(HERE, "thesis_meeting_prep_prototype.ipynb"), encoding="utf-8"))
    g = {"MODEL": "openrouter/google/gemini-3.1-flash-lite", "EMBED_MODEL": "openrouter/google/gemini-embedding-001"}
    for c in nb["cells"]:
        src = "".join(c["source"])
        if c["cell_type"] == "code" and ("HSLU_DOCS = [" in src or "def embed(" in src):
            exec(src, g)
    exec(open(os.path.join(HERE, "workflow_b4.py"), encoding="utf-8").read(), g)
    return g


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if not os.environ.get("OPENROUTER_API_KEY"):
        sys.exit("OPENROUTER_API_KEY is not set.")
    note = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    if not note.strip():
        sys.exit("The note is empty.")
    with contextlib.redirect_stdout(io.StringIO()):
        g = load()
    try:
        out, _ = g["prepare"](note, g["MODEL"], g["retrieve"])
    except Exception as e:
        sys.exit(f"No plan could be made, and nothing was guessed instead. Please try again. ({e})")
    print(g["as_text"](out))


if __name__ == "__main__":
    main()
