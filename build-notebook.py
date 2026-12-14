from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json

lesson = """# Retrieve evidence or route to a tool

At a help desk, a handbook answers what the policy says. A calculator answers what numbers add up to. Here, two narrow rules route a request to one source: a fixed document excerpt or integer addition. Unknown requests lead to abstention."""
implementation = """import re

GUIDE = {
    "retention": "Pilot uploads are retained for 14 days. Source: Fictional Pilot Guide, p. 2.",
    "approval": "A human reviewer approves outward-facing messages. Source: Fictional Pilot Guide, p. 3."
}

def route(request):
    normalized = request.strip().lower()
    addition = re.fullmatch(r"add (-?[0-9]{1,6}) and (-?[0-9]{1,6})[.!]?", normalized)
    if addition:
        left, right = map(int, addition.groups())
        return "calculator", left + right
    terms = set(re.findall(r"[a-z]+", normalized))
    matches = sorted(terms.intersection(GUIDE))
    if len(matches) == 1:
        return "retrieval", GUIDE[matches[0]]
    return "abstain", "I need one supported action or policy topic."
"""
examples = """examples = [
    "What is retention?",
    "Add 12 and -5",
    "How do I book a flight?",
    "Compare retention and approval"
]
for example in examples:
    kind, result = route(example)
    print(f"{kind}: {result}")

assert route(examples[0])[0] == "retrieval"
assert route(examples[1]) == ("calculator", 7)
assert all(route(q)[0] == "abstain" for q in examples[2:])
"""
cells = [{"cell_type":"markdown","id":"introduction","metadata":{},"source":lesson}]
namespace = {}
for count, (name, source) in enumerate([("route",implementation),("examples",examples)],1):
    stream = StringIO()
    with redirect_stdout(stream):
        exec(compile(source,name,"exec"),namespace)
    text = stream.getvalue()
    outputs = [{"output_type":"stream","name":"stdout","text":text}] if text else []
    cells.append({"cell_type":"code","id":name,"source":source,"metadata":{},"execution_count":count,"outputs":outputs})
notebook = {"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
path = Path(__file__).resolve().parent/"assets"/"retrieval-and-tool-routing.ipynb"
path.write_text(json.dumps(notebook,indent=2)+"\n",encoding="utf-8",newline="\n")
print(cells[-1]["outputs"][0]["text"])
