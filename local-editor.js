// Only loaded by the localhost preview. Keep source offsets out of the saved text.
const style = document.createElement('style');
style.textContent = `
  .article-tools { display:flex; gap:8px; align-items:center; margin-top:12px; }
  .article-tools.active {
    position:sticky; top:0; z-index:12; padding:10px 0; background:var(--bg);
    border-bottom:1px solid var(--border); margin-bottom:16px;
  }
  .article-tools button {
    background:var(--bg); color:var(--accent); border:1px solid var(--border);
    font:600 14px system-ui; border-radius:7px; padding:7px 16px; cursor:pointer;
  }
  .article-tools button:hover { border-color:var(--accent); }
  .article-tools .save { background:var(--accent); color:var(--bg); }
  .article-tools [role=status] { font:14px system-ui; color:var(--muted); margin-right:auto; }
  #content [contenteditable=true] { cursor:text; min-height:1em; outline:none; scroll-margin-top:90px; }
  #content [contenteditable=true] a { cursor:text; }
  #content [contenteditable=true]:hover { background:color-mix(in srgb,var(--accent) 5%,transparent); }
  #content [contenteditable=true]:focus { box-shadow:-2px 0 var(--accent); padding-left:10px; margin-left:-10px; }
  @media(max-width:760px){.article-tools.active {top:54px}}
`;
document.head.append(style);

// Add temporary end-of-line markers before rendering. Equal paragraphs and
// paragraphs next to hidden Obsidian comments must never be confused.
function markedSource(source) {
  const regions = [];
  let fence = '', offset = 0, hidden = false;
  const md = source.split('\n').map(line => {
    const start = offset;
    offset += line.length + 1;
    const comment = hidden || line.includes('%%');
    if ((line.match(/%%/g) || []).length % 2) hidden = !hidden;
    if (comment) return line;
    const delimiter = line.match(/^\s*(```|~~~)/)?.[1];
    if (delimiter && (!fence || fence === delimiter)) {
      fence = fence ? '' : delimiter;
      return line;
    }
    if (fence || !line.trim() || /^\s*(?:<|!\[|\||\[.*\]:|[-*_]{3,}\s*$|\.$|>\s*\[!)/.test(line)) return line;
    const prefix = line.match(/^\s*(?:>\s*\??\s*)?(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+|&&?\s+|€\s+)?/)[0];
    const value = line.slice(prefix.length).trimEnd();
    if (!value || value.includes('![') || value.includes('|') && !value.includes('[[')) return line;
    const end = prefix.length + value.length;
    const id = regions.push({start:start+prefix.length, end:start+end, prefix, value}) - 1;
    return line.slice(0,end) + '<span data-edit-line="' + id + '"></span>' + line.slice(end);
  }).join('\n');
  return {md, regions};
}

function inlineText(node) {
  if (node.nodeType === Node.TEXT_NODE) return node.data.replace(/\u00a0/g, ' ');
  if (node.tagName === 'BR') return '\n';
  const text = Array.from(node.childNodes, inlineText).join('');
  if (!text) return '';
  if (node.tagName === 'A' || node.classList.contains('wikilink-missing')) {
    const link = node.originalLink;
    if (!link) return text;
    if (text === link.label) return link.raw;
    if (link.raw.startsWith('[[')) return '[[' + link.raw.slice(2,-2).split('|')[0] + '|' + text + ']]';
    if (link.raw.startsWith('[')) return '[' + text + link.raw.slice(link.raw.indexOf(']('));
    return text;
  }
  const mark = {STRONG:'**', B:'**', EM:'_', I:'_', CODE:'`', MARK:'==', DEL:'~~', S:'~~'}[node.tagName];
  if (mark && text.trim()) return text.replace(/^(\s*)([\s\S]*?)(\s*)$/, (_,a,b,c) => a+mark+b+mark+c);
  return text;
}

function editingBlocks(root, source) {
  const {md,regions} = markedSource(source);
  const draft = document.createElement('article');
  draft.innerHTML = DOMPurify.sanitize(marked.parse(stripComments(md)));
  const groups = new Map();
  for (const marker of draft.querySelectorAll('[data-edit-line]')) {
    const el = marker.closest('p,li,h1,h2,h3,h4,h5,h6');
    const region = regions[Number(marker.dataset.editLine)];
    marker.remove();
    if (!el || !region || el.closest('pre,table')) continue;
    if (!groups.has(el)) groups.set(el, []);
    groups.get(el).push(region);
  }
  const changes = [];
  for (const [el, lines] of groups) {
    const first = lines[0], last = lines.at(-1);
    if (el.querySelector('img,svg,ul,ol,input,button') || source.slice(first.start,last.end).includes('%%')) continue;
    // Leave complex markup alone unless the source matches the entire block.
    const expected = document.createElement('div');
    expected.innerHTML = DOMPurify.sanitize(marked.parseInline(lines.map(l=>l.value).join('\n')));
    if (expected.textContent.trim() !== el.textContent.trim()) continue;
    const links = Array.from(el.querySelectorAll('a,.wikilink-missing'));
    const originals = [];
    marked.walkTokens(marked.lexer(lines.map(l=>l.value).join('\n')), token => {
      if (['link','wikilink','tag'].includes(token.type)) originals.push(token.raw);
    });
    if (links.length !== originals.length) continue;
    links.forEach((a,i) => { a.originalLink = {raw:originals[i], label:a.textContent}; });
    const read = () => inlineText(el).trimEnd();
    const before = read();
    el.contentEditable = 'true';
    el.spellcheck = true;
    changes.push({first,last,read,before,lines,el});
  }
  wrapFooter(draft);
  for (const h of draft.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
    h.id = 'h-' + slugify(h.textContent);
  }
  root.append(...draft.childNodes);
  return changes;
}

function applyEdits(source, changes) {
  let text = source;
  for (const {first,last,read,before,lines,el} of [...changes].reverse()) {
    const current = read();
    if (current === before || !el.isConnected) continue;
    const quote = first.prefix.match(/^\s*>\s*/)?.[0] || '';
    const value = current.split('\n').map((line,i) => {
      if (!i) return line;
      const gap = lines[i] && source.slice(lines[i-1].end, lines[i].start);
      return (gap || '\n'+quote) + line;
    }).join('');
    const start = value ? first.start : first.start-first.prefix.length;
    text = text.slice(0,start) + value + text.slice(last.end);
  }
  return text;
}

export function attachEditor(header, path, original, onSaved) {
  const root = header.parentElement;
  const tools = document.createElement('div');
  tools.className = 'article-tools';
  tools.innerHTML = '<button>Edit</button>';
  header.append(tools);
  tools.firstChild.onclick = () => {
    const source = original.replace(/\r\n/g,'\n');
    const old = [...root.childNodes].filter(n => n !== header);
    old.forEach(n => n.remove());
    const changes = editingBlocks(root,source);
    header.after(tools);
    tools.classList.add('active');
    tools.innerHTML = '<span role="status">Editing</span><button>Cancel</button><button class="save">Save</button>';
    const [cancel, save] = tools.querySelectorAll('button');
    const status = tools.firstChild;
    const events = new AbortController();
    const options = {signal:events.signal};
    const dirty = () => applyEdits(source,changes) !== source;
    const leave = () => {
      events.abort();
      root.replaceChildren(header,...old);
      tools.remove();
      attachEditor(header,path,original,onSaved);
    };
    const discard = () => {
      if (save.disabled || (dirty() && !confirm('Discard your changes?'))) return false;
      leave();
      return true;
    };
    cancel.onclick = discard;
    root.addEventListener('click', e => {
      if (e.target.closest('a')) { e.preventDefault(); e.stopImmediatePropagation(); }
    }, {...options,capture:true});
    root.addEventListener('input', () => { status.textContent = 'Unsaved changes'; }, options);
    root.addEventListener('paste', e => {
      if (!e.target.isContentEditable) return;
      e.preventDefault();
      document.execCommand('insertText',false,e.clipboardData.getData('text/plain'));
    }, options);
    root.addEventListener('beforeinput', e => {
      if (e.inputType !== 'insertParagraph') return;
      e.preventDefault();
      document.execCommand('insertLineBreak');
      if (e.target.tagName === 'P' && !e.target.closest('blockquote')) document.execCommand('insertLineBreak');
    }, options);
    window.addEventListener('beforeunload', e => {
      if (dirty()) { e.preventDefault(); e.returnValue = ''; }
    }, options);
    const url = location.href;
    window.addEventListener('hashchange', e => {
      if (discard()) return;
      e.stopImmediatePropagation();
      history.replaceState(null,'',url);
    }, {...options,capture:true});
    document.addEventListener('keydown', e => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') {
        e.preventDefault();
        save.click();
      }
    }, options);
    save.onclick = async () => {
      const text = applyEdits(source,changes);
      if (text === source) return leave();
      save.disabled = cancel.disabled = true;
      status.textContent = 'Saving…';
      changes.forEach(c => c.el.contentEditable = 'false');
      try {
        const response = await fetch('/_save', {
          method:'POST', headers:{'Content-Type':'application/json'},
          body:JSON.stringify({path,original,text})
        });
        const message = await response.text();
        if (!response.ok) throw Error(response.status === 409 ? message : 'Could not save. Check the preview server.');
        events.abort();
        if (message) alert(message);
      } catch (error) {
        status.textContent = error.message;
        changes.forEach(c => c.el.contentEditable = 'true');
        save.disabled = cancel.disabled = false;
        return;
      }
      await onSaved();
    };
    changes.find(c => c.el.isConnected)?.el.focus({preventScroll:true});
  };
}
