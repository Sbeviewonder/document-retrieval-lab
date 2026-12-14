# Document Retrieval and Tool Routing

Two offline examples of making a model workflow explainable. The command-line retrieval demo returns a page-linked excerpt from a fictional PDF or abstains on weak matches. The notebook routes a narrow policy lookup or a signed-integer calculation, and abstains on ambiguous requests.

```powershell
node ask.mjs "How many days are uploads retained?"
node ask.mjs "What is the Wi-Fi password?"
node --test
py build-notebook.py
```

The PDF is bundled for checking the excerpts. Retrieval ranks a fixed set of extracted passages by keyword overlap. It does not require a model account or dynamic PDF parsing. The notebook generator executes its example cells locally before writing the output.

[PDF and cited passages](https://sbeviewonder.github.io/demos.html#pdf) · [Notebook case study](https://sbeviewonder.github.io/case-studies/study-guide.html)
