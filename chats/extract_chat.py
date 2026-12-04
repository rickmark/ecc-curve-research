"""Extract code, tool inputs, artifacts and doc edits from a claude.ai chat JSON export.
Usage: python3 -I extract_chat.py <chat.json> <outdir>
"""
import json, sys, os, re, hashlib

src, outdir = sys.argv[1], sys.argv[2]
j = json.load(open(src))
os.makedirs(outdir, exist_ok=True)
name = j.get('name', '')
msgs = j.get('chat_messages', [])
index = []
def save(sub, fname, text):
    d = os.path.join(outdir, sub); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, fname)
    open(p, 'w').write(text)
    index.append((sub + '/' + fname, len(text)))
    return p

n_code = n_tool = n_art = n_doc = 0
for m in msgs:
    i = m.get('index'); sender = m.get('sender')
    for ci, c in enumerate(m.get('content', [])):
        t = c.get('type')
        if t == 'text' and sender == 'assistant':
            for k, mm in enumerate(re.finditer(r"```(\w*)\n(.*?)```", c.get('text', ''), re.S)):
                lang, body = mm.group(1) or 'txt', mm.group(2)
                if len(body.strip()) < 40: continue
                ext = {'python':'py','py':'py','bash':'sh','sh':'sh','html':'html','json':'json','javascript':'js'}.get(lang.lower(), 'txt')
                n_code += 1
                save('code-blocks', f'msg{i:03d}-{ci}-{k}.{ext}', body)
        elif t == 'tool_use':
            nm = c.get('name', ''); inp = c.get('input') or {}
            if nm in ('code_execution', 'bash_tool', 'repl', 'bash_code_execution', 'text_editor_code_execution'):
                code = inp.get('code') or inp.get('command') or ''
                ft = inp.get('file_text') or ''
                if ft:
                    n_tool += 1
                    pth = (inp.get('path') or f'file{n_tool}').replace('/', '_')
                    save('tool-files', f'msg{i:03d}-{ci}-{pth}', ft)
                if code and len(code.strip()) > 20:
                    n_tool += 1
                    ext = 'sh' if nm == 'bash_tool' else 'py'
                    save('tool-inputs', f'msg{i:03d}-{ci}-{nm}.{ext}', code)
            elif nm.lower().startswith('artifact') or nm == 'Artifact':
                n_art += 1
                title = re.sub(r'[^A-Za-z0-9._ -]+', '_', inp.get('title') or inp.get('id') or f'artifact{n_art}')
                content = inp.get('content') or ''
                if content:
                    ext = 'html' if 'html' in (inp.get('type') or '') else 'md' if 'markdown' in (inp.get('type') or '') else 'txt'
                    save('artifacts', f'msg{i:03d}-{ci}-{title}.{ext}', content)
                else:
                    save('artifacts', f'msg{i:03d}-{ci}-{title}.update.json', json.dumps(inp, indent=1, ensure_ascii=False))
            elif nm.startswith('Claude Docs'):
                n_doc += 1
                save('doc-edits', f'msg{i:03d}-{ci}-{nm.split(":")[-1]}.json', json.dumps(inp, indent=1, ensure_ascii=False))
        elif t == 'tool_result':
            # keep results of code execution (stdout) alongside
            nm = c.get('name', '')
            if nm in ('code_execution', 'bash_tool', 'bash_code_execution'):
                parts = c.get('content') or []
                txt = ''
                for p in parts:
                    if isinstance(p, dict):
                        txt += p.get('text') or p.get('stdout') or ''
                        if p.get('stderr'): txt += '\n[stderr]\n' + p['stderr']
                if txt.strip():
                    save('tool-outputs', f'msg{i:03d}-{ci}-{nm}.txt', txt)
    for a in m.get('attachments') or []:
        if a.get('extracted_content'):
            save('attachments', f"msg{i:03d}-{re.sub(r'[^A-Za-z0-9._-]+','_',a.get('file_name','att'))}.txt", a['extracted_content'])

# plain transcript
lines = [f"# {name}", f"created {j.get('created_at')} updated {j.get('updated_at')} messages {len(msgs)}", '']
for m in msgs:
    lines.append(f"## [{m.get('index')}] {m.get('sender')} {m.get('created_at','')}")
    for c in m.get('content', []):
        t = c.get('type')
        if t == 'text': lines.append(c.get('text', ''))
        elif t == 'tool_use': lines.append(f"[tool_use {c.get('name')}] " + json.dumps(c.get('input'), ensure_ascii=False)[:400])
        elif t == 'tool_result': lines.append(f"[tool_result {c.get('name')}]")
    lines.append('')
save('', 'transcript.md', '\n'.join(lines))
with open(os.path.join(outdir, 'INDEX.md'), 'w') as f:
    f.write(f"# Extraction index: {name}\n\nSource chat uuid: {j.get('uuid')}\nMessages: {len(msgs)}\n\n")
    f.write(f"code blocks {n_code}, tool inputs {n_tool}, artifact calls {n_art}, doc edits {n_doc}\n\n")
    for p, l in index: f.write(f"- {p} ({l} chars)\n")
print(name, len(msgs), 'code', n_code, 'tool', n_tool, 'art', n_art, 'doc', n_doc)
