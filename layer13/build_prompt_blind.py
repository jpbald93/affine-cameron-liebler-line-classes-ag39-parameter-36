#!/usr/bin/env python3
from pathlib import Path
root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperACL36')
extract = (root / 'layer13/blind_extract.txt').read_text()
prompt = """You are a mathematician. Below is an extract from a mathematics draft. You may read ONLY the text below; do not consult any file, tool, memory or other source, and say so at the end.

Your task: restate, completely and in your own words, EVERY numbered statement and named table in the extract, in the order they appear:
- For each item give its printed label (e.g. "Definition 2.1", "Lemma 2.1", "Theorem 3.1", "Remark 4.3", "Table 2"), and then its precise statement: the objects, the hypotheses, all quantifiers, the conclusion and every numerical value. Do not prove anything.
- Mark as `AMBIGUOUS: <the alternative reading>` any place where the text leaves the statement genuinely ambiguous or relies on a definition you had to infer.
- Then list, separately, every definition or notation the text uses without defining it precisely (e.g. degree, plane type, j_σ, parallel class, index, two-weight case).
- End with the line: "I read only the text of this message."

OUTPUT: Markdown, no preamble, no praise, no extra commentary.

---

"""
out = prompt + extract
(root / 'layer13/prompt_blind_argon.txt').write_text(out)
print('chars', len(out))
