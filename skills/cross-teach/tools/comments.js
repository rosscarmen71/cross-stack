/* Comments on a lesson page, answered by the teacher in the background.
   lesson-server.py adds this script to every HTML page it serves. The learner
   highlights a sentence, clicks the + beside a block, or asks a general
   question. Each comment becomes a thread in the side panel, and its answer
   arrives there while the learner reads on. An answer, or chosen parts of it,
   can be added into the lesson itself, where it takes comments like the rest
   of the lesson and can be closed and opened again. The learner can also
   write their own notes into the lesson, with pictures. The script also shows a glossary
   word's definition when the pointer rests on it. */
(() => {
  if (window.__teachComments) return;
  window.__teachComments = true;

  const API = '/__teach__/';
  const PAGE = decodeURIComponent(location.pathname).replace(/^\//, '');
  const root = document.querySelector('main') || document.body;
  const BLOCKS = 'p, li, h1, h2, h3, h4, figure, table, blockquote, pre, .formula';
  const squash = (s) => (s || '').replace(/\s+/g, ' ').trim();
  const el = (tag, cls, text) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text != null) node.textContent = text;
    return node;
  };

  const css = `
  .tc-ui, .tc-ui * { box-sizing: border-box; }
  .tc-ui { font: 15px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif; color: #1f2328; }
  .tc-ui button { font: inherit; cursor: pointer; }
  @media (min-width: 1100px) { html.tc-open body { margin-right: var(--tc-w, 410px); } }
  #tc-panel { position: fixed; top: 0; right: 0; bottom: 0; width: var(--tc-w, 410px); max-width: 100vw; z-index: 9000;
    background: #f6f5f1; border-left: 1px solid #d9d5ca; display: none; flex-direction: column; }
  html.tc-open #tc-panel { display: flex; }
  #tc-head { display: flex; align-items: center; gap: 8px; padding: 12px 14px; border-bottom: 1px solid #d9d5ca; background: #fff; }
  #tc-head b { flex: 1; font-size: 15px; }
  #tc-list { flex: 1; overflow-y: auto; padding: 12px; display: flex; flex-direction: column; gap: 12px; }
  .tc-hint { color: #5b6470; font-size: 14px; padding: 6px 4px; }
  .tc-btn { border: 1px solid #c9c4b6; background: #fff; border-radius: 7px; padding: 5px 11px; color: #1f2328; }
  .tc-btn:hover { background: #f0eee7; }
  .tc-btn.tc-main { background: #1d4f91; border-color: #1d4f91; color: #fff; font-weight: 600; }
  .tc-btn.tc-main:hover { background: #173f75; }
  .tc-btn:disabled { opacity: .5; cursor: default; }
  .tc-x { border: 0; background: none; font-size: 20px; line-height: 1; color: #5b6470; padding: 2px 6px; }
  .tc-card { background: #fff; border: 1px solid #d9d5ca; border-radius: 10px; padding: 11px 12px; }
  .tc-card.tc-new { border-color: #1d4f91; box-shadow: 0 0 0 3px #1d4f9126; }
  .tc-card.tc-focus { border-color: #b98900; box-shadow: 0 0 0 3px #f5c84255; }
  .tc-quote { display: block; width: 100%; text-align: left; border: 0; border-left: 3px solid #f5c842; background: #fdf6dc;
    padding: 5px 9px; border-radius: 0 6px 6px 0; font: italic 13.5px/1.4 Georgia, serif; color: #4a4636; margin-bottom: 8px; }
  .tc-quote.tc-whole { font: 12px system-ui, sans-serif; color: #5b6470; background: #f0eee7; border-left-color: #c9c4b6; cursor: default; }
  .tc-me { background: #e8eef8; border-radius: 9px; padding: 6px 10px; margin: 6px 0 6px 28px; white-space: pre-wrap; }
  .tc-answer { margin: 8px 0; overflow-wrap: anywhere; }
  .tc-answer p { margin: 6px 0; }
  .tc-answer ul, .tc-answer ol { margin: 6px 0; padding-left: 20px; }
  .tc-answer figure { margin: 9px 0; padding: 8px; background: #fff; border: 1px solid #d9d5ca; border-radius: 8px; cursor: zoom-in; }
  .tc-answer figure svg { display: block; width: 100%; height: auto; }
  .tc-answer figcaption { font-size: 12.5px; color: #5b6470; margin-top: 5px; }
  .tc-answer table { border-collapse: collapse; font-size: 13px; width: 100%; }
  .tc-answer th, .tc-answer td { border-bottom: 1px solid #e3dfd3; padding: 4px 6px; text-align: left; }
  .tc-answer .formula { margin: 9px 0; padding: 8px 10px; }
  .tc-answer .formula .eq { font-size: 18px; }
  .tc-answer .formula dl { font-size: 13px; }
  .tc-answer.tc-asking { background: #eef6f0; border-left: 3px solid #2f7d4f; border-radius: 0 8px 8px 0; padding: 4px 10px; }
  .tc-working { display: flex; align-items: center; gap: 8px; color: #5b6470; font-size: 13.5px; margin: 8px 0 2px; }
  .tc-spin { width: 14px; height: 14px; border: 2px solid #c9c4b6; border-top-color: #1d4f91; border-radius: 50%; flex: none; animation: tc-spin .8s linear infinite; }
  @keyframes tc-spin { to { transform: rotate(360deg); } }
  .tc-error { color: #9b2c2c; font-size: 13.5px; margin: 8px 0; }
  .tc-form textarea { width: 100%; border: 1px solid #c9c4b6; border-radius: 7px; padding: 7px 9px; font: inherit; resize: vertical; min-height: 38px; background: #fff; color: inherit; }
  .tc-form textarea:focus { outline: 2px solid #1d4f9155; border-color: #1d4f91; }
  .tc-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; align-items: center; }
  .tc-chip { border: 1px solid #c9c4b6; background: #faf9f5; border-radius: 99px; padding: 3px 10px; font-size: 13px; color: #1f2328; }
  .tc-chip:hover { background: #e8eef8; border-color: #1d4f91; }
  .tc-foot { display: flex; justify-content: flex-end; margin-top: 4px; }
  .tc-link { border: 0; background: none; color: #5b6470; font-size: 12.5px; text-decoration: underline; padding: 2px; }
  .tc-composer { border-color: #1d4f91; }
  #tc-fab { position: fixed; right: 18px; bottom: 18px; z-index: 9000; border: 0; border-radius: 99px; padding: 10px 16px;
    background: #1d4f91; color: #fff; font-weight: 600; box-shadow: 0 3px 12px #0003; }
  html.tc-open #tc-fab { display: none; }
  #tc-fab.tc-pulse { animation: tc-pulse 1.2s ease-in-out infinite; background: #2f7d4f; }
  @keyframes tc-pulse { 50% { transform: scale(1.07); } }
  #tc-sel, #tc-plus { position: absolute; z-index: 8999; display: none; }
  #tc-sel { border: 0; border-radius: 7px; padding: 6px 11px; background: #1f2328; color: #fff; font-weight: 600; font-size: 14px; box-shadow: 0 3px 10px #0004; }
  #tc-plus { width: 24px; height: 24px; border-radius: 50%; border: 1px solid #c9c4b6; background: #fff; color: #5b6470; font-size: 16px; line-height: 20px; padding: 0; text-align: center; }
  #tc-plus:hover { background: #1d4f91; border-color: #1d4f91; color: #fff; }
  #tc-toast { position: fixed; left: 18px; bottom: 18px; z-index: 9001; display: none; border: 0; border-radius: 9px; padding: 10px 14px;
    background: #2f7d4f; color: #fff; font-weight: 600; box-shadow: 0 3px 12px #0003; max-width: 320px; text-align: left; }
  #tc-zoom { position: fixed; inset: 0; z-index: 9100; display: none; background: #000a; align-items: center; justify-content: center; padding: 4vmin; cursor: zoom-out; }
  #tc-zoom > div { background: #fff; border-radius: 12px; padding: 20px; width: min(1000px, 96vw); max-height: 92vh; overflow: auto; }
  #tc-zoom svg { display: block; width: 100%; height: auto; }
  mark.tc-mark { background: #fde68a; color: inherit; cursor: pointer; border-radius: 2px; padding: 0; }
  mark.tc-mark.tc-live, .tc-blockmark.tc-live { background: #fbbf24; }
  .tc-blockmark { box-shadow: -4px 0 0 #f5c842; cursor: pointer; }
  #tc-grip { position: absolute; left: -4px; top: 0; bottom: 0; width: 9px; cursor: col-resize; z-index: 1; }
  #tc-grip::after { content: ""; position: absolute; left: 3px; top: 0; bottom: 0; width: 3px; background: transparent; transition: background .15s; }
  #tc-grip:hover::after, html.tc-dragging #tc-grip::after { background: #1d4f91; }
  html.tc-dragging, html.tc-dragging * { user-select: none !important; cursor: col-resize !important; }
  .tc-note { font-size: 13px; color: #5b6470; background: #fdf6dc; border-radius: 7px; padding: 5px 9px; margin: 6px 0; display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: center; }
  .tc-note span { flex: 1 1 auto; }
  .tc-mergerow { border-top: 1px dashed #d9d5ca; padding-top: 7px; margin: 8px 0; }
  .tc-pickhint { font-size: 13px; color: #5b6470; flex: 1; }
  .tc-picking > * { cursor: pointer; outline: 2px dashed #c9c4b6; outline-offset: 3px; border-radius: 4px; opacity: .6; }
  .tc-picking > *:hover { outline-color: #1d4f91; opacity: .85; }
  .tc-picking > .tc-picked { outline: 2px solid #1d4f91; background: #e8eef8; opacity: 1; }
  .tc-picking figure { cursor: pointer; }
  .tc-merged { margin: 1.2rem 0; padding: .7rem 1rem .8rem; border-left: 4px solid #f5c842; background: #fffdf2; border-radius: 0 .5rem .5rem 0; }
  .tc-merged.tc-live { box-shadow: 0 0 0 3px #f5c84277; }
  .tc-merged figure svg { display: block; width: 100%; height: auto; max-width: 34rem; margin: 0 auto; }
  .tc-merged-bar { display: flex; flex-wrap: wrap; gap: 4px 12px; align-items: center; font-size: 12.5px; color: #5b6470; margin-bottom: .3rem; }
  .tc-merged-bar span { flex: 1 1 12rem; font-style: italic; white-space: pre-wrap; overflow-wrap: anywhere; }
  .tc-term { text-decoration: underline dotted #7d8794; text-decoration-thickness: 1.5px; text-underline-offset: 3px; cursor: help; }
  #tc-tip { position: absolute; z-index: 9200; display: none; max-width: 300px; background: #1f2328; color: #fff; border-radius: 8px;
    padding: 8px 11px; font-size: 13.5px; line-height: 1.4; box-shadow: 0 4px 14px #0004; pointer-events: none; }
  #tc-tip b { display: block; color: #fde68a; margin-bottom: 2px; }
  .about-formula { display: block; background: #eddff7 !important; text-decoration: none !important; border-radius: .5rem; padding: .5rem .9rem; margin: 1rem 0; }
  .about-formula > :first-child { margin-top: .3rem; }
  .about-formula > :last-child { margin-bottom: .3rem; }
  .about-formula .formula { display: block; width: auto; background: transparent !important; border: 1.5px solid #c7a6e0; text-decoration: none !important; }
  .about-formula mark.tc-mark { background: #fde68a; }
  .tc-answer .about-formula { padding: .3rem .6rem; }
  .tc-merged.tc-shut > :not(.tc-merged-bar) { display: none; }
  .tc-merged.tc-shut { padding-bottom: .7rem; }
  .tc-merged.tc-shut .tc-merged-bar { margin-bottom: 0; }
  .tc-fold { border: 1px solid #c9c4b6; background: #fff; border-radius: 6px; padding: 1px 8px; font-size: 12.5px; color: #1f2328; }
  .tc-fold:hover { background: #f0eee7; }
  .tc-merged .tc-merged { margin-left: 0; }
  #tc-pen { position: absolute; z-index: 8999; display: none; width: 24px; height: 24px; border-radius: 50%; border: 1px solid #c9c4b6; background: #fff; color: #5b6470; font-size: 13px; line-height: 20px; padding: 0; text-align: center; }
  #tc-pen:hover { background: #2f7d4f; border-color: #2f7d4f; color: #fff; }
  .tc-mynote { margin: 1.2rem 0; padding: .6rem 1rem .8rem; border-left: 4px solid #2f7d4f; background: #f3faf5; border-radius: 0 .5rem .5rem 0; }
  .tc-mynote-bar { display: flex; gap: 4px 12px; align-items: center; font-size: 12.5px; color: #5b6470; margin-bottom: .3rem; }
  .tc-mynote-bar span { flex: 1; font-style: italic; }
  .tc-mynote-edit { min-height: 1.6em; outline: none; overflow-wrap: anywhere; }
  .tc-mynote-edit:focus { box-shadow: 0 0 0 2px #2f7d4f55; border-radius: 4px; }
  .tc-mynote-edit:empty::before { content: "Write your own note here. Paste or drop a picture, or press Add picture."; color: #8a929c; }
  .tc-mynote-edit img { max-width: 100%; height: auto; display: block; margin: .5rem 0; border-radius: 6px; cursor: pointer; }
  .tc-mynote-edit img.tc-picked { outline: 3px solid #2f7d4f; }
  #tc-imgx { position: absolute; z-index: 9000; display: none; border: 0; border-radius: 7px; padding: 5px 10px; background: #9b2c2c; color: #fff; font-weight: 600; font-size: 13px; box-shadow: 0 3px 10px #0004; }
  @media print { .tc-mynote-edit:empty::before { content: ""; } }
  @media print { .tc-ui { display: none !important; } html.tc-open body { margin-right: 0; } }
  `;
  document.head.appendChild(el('style')).textContent = css;

  /* ---------- the page's text, as one string over its text nodes ---------- */
  /* A scope is the lesson itself, or one answer the learner added into it.
     Each has its own text and its own blocks, so adding or removing an answer
     never shifts a highlight anywhere else. */
  const scopeOf = (node) => {
    const start = node && (node.nodeType === 1 ? node : node.parentElement);
    return (start && start.closest('.tc-merged')) || root;
  };
  const scopeFor = (thread) => (thread.within ? root.querySelector(`.tc-merged[data-key="${thread.within}"]`) : root);
  function textNodes(scope = root) {
    const walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT, {
      acceptNode: (n) => (!n.parentElement || n.parentElement.closest('script, style, .tc-ui, .tc-skip') || scopeOf(n) !== scope)
        ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
    });
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    return nodes;
  }
  const blockOf = (node) => {
    const start = node && (node.nodeType === 1 ? node : node.parentElement);
    return start ? start.closest(BLOCKS) : null;
  };
  const blocks = (scope = root) => Array.from(scope.querySelectorAll(BLOCKS))
    .filter((b) => !b.closest('.tc-ui, .tc-skip') && scopeOf(b) === scope);
  function headingBefore(node) {
    let found = '';
    for (const h of root.querySelectorAll('h1, h2, h3')) {
      if (h === node || (h.compareDocumentPosition(node) & Node.DOCUMENT_POSITION_FOLLOWING)) found = squash(h.textContent);
    }
    return found;
  }

  function selectionDraft() {
    const sel = getSelection();
    if (!sel.rangeCount || sel.isCollapsed) return null;
    const range = sel.getRangeAt(0);
    if (!root.contains(range.commonAncestorContainer)) return null;
    const scope = scopeOf(range.startContainer);
    let pos = 0, start = -1, raw = '';
    for (const n of textNodes(scope)) {
      if (range.intersectsNode(n)) {
        const a = n === range.startContainer ? range.startOffset : 0;
        const b = n === range.endContainer ? range.endOffset : n.data.length;
        if (b > a) { if (start < 0) start = pos + a; raw += n.data.slice(a, b); }
      }
      pos += n.data.length;
    }
    if (!squash(raw)) return null;
    const lead = raw.length - raw.trimStart().length;
    raw = raw.trim();
    const block = blockOf(range.startContainer);
    return { quote: squash(raw), start: start + lead, length: raw.length, within: scope === root ? '' : scope.dataset.key,
      context: block ? squash(block.textContent).slice(0, 1500) : '', heading: headingBefore(block || root) };
  }
  function blockDraft(block) {
    const scope = scopeOf(block);
    return { quote: '', block: blocks(scope).indexOf(block), within: scope === root ? '' : scope.dataset.key, context: squash(block.textContent).slice(0, 1500) || '(a figure)',
      heading: headingBefore(block) };
  }

  /* ---------- marks in the lesson ---------- */
  function clearMarks() {
    for (const m of root.querySelectorAll('mark.tc-mark')) {
      const parent = m.parentNode;
      while (m.firstChild) parent.insertBefore(m.firstChild, m);
      m.remove();
      parent.normalize();
    }
    for (const b of root.querySelectorAll('.tc-blockmark')) { b.classList.remove('tc-blockmark', 'tc-live'); delete b.dataset.tc; }
  }
  function markThread(thread, scope) {
    if (thread.quote && thread.start != null) {
      const nodes = textNodes(scope);
      const full = nodes.map((n) => n.data).join('');
      let start = thread.start, length = thread.length || thread.quote.length;
      if (squash(full.slice(start, start + length)) !== thread.quote) {
        start = full.indexOf(thread.quote);
        length = thread.quote.length;
        if (start < 0) return;
      }
      let pos = 0;
      const cuts = [];
      for (const n of nodes) {
        const a = Math.max(start, pos) - pos, b = Math.min(start + length, pos + n.data.length) - pos;
        if (b > a && n.data.slice(a, b).trim() && !n.parentElement.closest('svg')) cuts.push([n, a, b]);
        pos += n.data.length;
      }
      for (const [n, a, b] of cuts) {
        const piece = n.splitText(a);
        piece.splitText(b - a);
        const mark = el('mark', 'tc-mark');
        mark.dataset.tc = thread.id;
        piece.parentNode.insertBefore(mark, piece);
        mark.appendChild(piece);
      }
    } else if (thread.block != null && thread.block >= 0) {
      const all = blocks(scope);
      const head = (thread.context || '').slice(0, 40);
      let block = all[thread.block];
      if (!block || !squash(block.textContent).startsWith(head)) block = all.find((b) => head && squash(b.textContent).startsWith(head));
      // One part can carry several questions, so its ids are kept as a list.
      if (block) { block.classList.add('tc-blockmark'); block.dataset.tc = ((block.dataset.tc || '') + ' ' + thread.id).trim(); }
    }
  }
  const anchorOf = (id) => root.querySelector(`[data-tc~="${id}"]`);
  function remark() {
    root.querySelectorAll('.tc-merged').forEach((n) => n.remove());
    clearMarks();
    place('', root);
  }

  /* ---------- vocabulary: a glossary word shows its definition ---------- */
  const glossary = new Map();
  let termPattern = null;
  async function loadGlossary() {
    const reply = await fetch('/reference/glossary.html');
    if (!reply.ok) return;
    const doc = new DOMParser().parseFromString(await reply.text(), 'text/html');
    const add = (name, meaning) => {
      meaning = squash(meaning);
      if (!meaning) return;
      for (const one of squash(name.replace(/\([^)]*\)/g, '')).split(/\s*,\s*/)) {
        if (/^[A-Za-z][A-Za-z' -]{2,}$/.test(one)) glossary.set(one.toLowerCase(), { term: one, meaning });
      }
    };
    for (const dt of doc.querySelectorAll('dt')) {
      const dd = dt.nextElementSibling;
      if (dd && dd.localName === 'dd' && !dt.closest('.formula')) add(dt.textContent, dd.textContent);
    }
    for (const tr of doc.querySelectorAll('tr')) {
      const cells = tr.querySelectorAll('td');
      if (cells.length > 1) add((cells[0].querySelector('strong, b, dfn') || cells[0]).textContent, cells[1].textContent);
    }
    const names = Array.from(glossary.keys()).sort((a, b) => b.length - a.length)
      .map((n) => n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/ /g, '\\s+'));
    if (names.length) termPattern = new RegExp('\\b(' + names.join('|') + ')(e?s)?\\b', 'gi');
  }
  function lookup(text) {
    const key = squash(text).toLowerCase();
    return glossary.get(key) || glossary.get(key.replace(/es$/, '')) || glossary.get(key.replace(/s$/, ''));
  }
  function decorateTerms(container, lesson) {
    if (!termPattern) return;
    const skip = 'script, style, svg, a, code, h1, .tc-term, .tc-merged-bar, [data-def]' + (lesson ? ', .tc-ui, .tc-skip' : '');
    const walker = document.createTreeWalker(container, NodeFilter.SHOW_TEXT, {
      acceptNode: (n) => (n.parentElement && n.parentElement.closest(skip)) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
    });
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    for (const node of nodes) {
      const found = Array.from(node.data.matchAll(termPattern));
      for (const match of found.reverse()) {
        const piece = node.splitText(match.index);
        piece.splitText(match[0].length);
        const span = el('span', 'tc-term');
        piece.parentNode.insertBefore(span, piece);
        span.appendChild(piece);
      }
    }
  }

  /* ---------- answers the learner added into the lesson ---------- */
  function outerBlock(block) {
    for (;;) {
      const outer = block.parentElement && block.parentElement.closest('ul, ol, table, figure, blockquote, .formula');
      if (!outer || outer === root || !root.contains(outer) || scopeOf(outer) !== scopeOf(block)) break;
      block = outer;
    }
    return block;
  }
  function mergeTarget(thread) {
    const anchor = anchorOf(thread.id);
    return anchor ? outerBlock(anchor.matches(BLOCKS) ? anchor : anchor.closest(BLOCKS) || anchor) : null;
  }
  const SHUT = 'tc-shut:' + PAGE;
  const shut = new Set();
  try { for (const key of JSON.parse(localStorage.getItem(SHUT) || '[]')) shut.add(key); } catch (e) { /* private mode */ }
  function setShut(box, on) {
    box.classList.toggle('tc-shut', on);
    const fold = box.querySelector(':scope > .tc-merged-bar .tc-fold');
    fold.textContent = on ? '▸ Open' : '▾ Close';
    fold.setAttribute('aria-expanded', String(!on));
    if (on) shut.add(box.dataset.key); else shut.delete(box.dataset.key);
    try { localStorage.setItem(SHUT, JSON.stringify(Array.from(shut))); } catch (e) { /* private mode */ }
  }
  const openAround = (node) => {
    for (let box = node.closest('.tc-shut'); box; box = box.parentElement.closest('.tc-shut')) setShut(box, false);
  };
  /* Mark the scope's threads, put their added answers beneath them, then do
     the same inside each added answer. */
  function place(key, scope) {
    const mine = threads.filter((t) => (t.within || '') === key);
    for (const thread of mine) markThread(thread, scope);
    const last = new Map();
    for (const thread of mine) {
      thread.messages.forEach((message, index) => {
        if (message.role !== 'teacher' || !(message.merged || []).length) return;
        const pieces = Array.from(safeAnswer(message.html || '').children);
        const box = el('aside', 'tc-merged');
        box.dataset.tcm = thread.id;
        box.dataset.key = thread.id + ':' + index;
        const asked = thread.messages.slice(0, index).filter((m) => m.role === 'learner').pop();
        const bar = el('div', 'tc-ui tc-merged-bar');
        const fold = el('button', 'tc-fold'); fold.type = 'button'; fold.title = 'Close or open this added part';
        fold.onclick = () => setShut(box, !box.classList.contains('tc-shut'));
        const show = el('button', 'tc-link', 'Show the question'); show.type = 'button';
        show.onclick = () => focusCard(thread.id);
        const back = el('button', 'tc-link', 'Move back to questions'); back.type = 'button';
        back.onclick = () => merge(thread.id, index, []);
        bar.append(fold, el('span', null, 'From your question: “' + ((asked && asked.text) || '') + '”'), ...(thread.hidden ? [back] : [show, back]));
        box.append(bar);
        for (const i of message.merged) if (pieces[i]) box.append(pieces[i]);
        decorateTerms(box, false);
        const target = mergeTarget(thread);
        if (target) { (last.get(target) || target).after(box); last.set(target, box); } else scope.append(box);
        setShut(box, shut.has(box.dataset.key));
        place(box.dataset.key, box);
      });
    }
    for (const note of notes) {
      if ((note.within || '') !== key || (note.local && root.querySelector(`.tc-mynote[data-local="${note.local}"]`))) continue;
      const all = blocks(scope);
      const head = (note.context || '').slice(0, 40);
      let block = all[note.block];
      if (!block || !squash(block.textContent).startsWith(head)) block = all.find((b) => head && squash(b.textContent).startsWith(head));
      const box = noteBox(note);
      const target = block && outerBlock(block);
      if (target) { (last.get(target) || target).after(box); last.set(target, box); } else scope.append(box);
    }
  }

  /* ---------- the learner's own notes: text and pictures they put in the lesson ---------- */
  let notes = [];
  let notesLoaded = false;
  let placed = false;
  const saving = new Map();
  const queue = new WeakMap();
  function saveNote(note, soon) {
    clearTimeout(saving.get(note));
    // One save at a time for a note, so a new note is never stored twice.
    const send = () => {
      const next = (queue.get(note) || Promise.resolve()).then(async () => {
        if (!notes.includes(note)) return;
        const kept = (await post('note', { id: note.id, within: note.within, block: note.block, context: note.context, html: note.html })).note;
        if (kept) note.id = kept.id;
      }).catch(() => {});
      queue.set(note, next);
    };
    if (soon) saving.set(note, setTimeout(send, 500)); else send();
  }
  async function dropNote(note, box) {
    clearTimeout(saving.get(note));
    notes = notes.filter((n) => n !== note);
    box.remove();
    imgX.style.display = 'none';
    await queue.get(note);
    if (note.id) await post('note-delete', { id: note.id });
  }
  async function addPictures(note, edit, files, range) {
    for (const file of files) {
      if (!/^image\//.test(file.type)) continue;
      const data = await new Promise((done) => {
        const reader = new FileReader();
        reader.onload = () => done(String(reader.result).split(',')[1] || '');
        reader.readAsDataURL(file);
      });
      const reply = await post('image', { data });
      if (!reply.url) { alert(reply.error || 'That picture could not be added.'); continue; }
      const img = el('img'); img.src = reply.url; img.alt = file.name || '';
      if (range && edit.contains(range.commonAncestorContainer)) { range.collapse(false); range.insertNode(img); range.setStartAfter(img); }
      else edit.append(img);
    }
    note.html = edit.innerHTML;
    saveNote(note);
  }
  let seq = 0;
  function noteBox(note) {
    note.local = note.local || 'n' + (++seq);
    const box = el('aside', 'tc-mynote tc-skip');
    box.dataset.local = note.local;
    const bar = el('div', 'tc-ui tc-mynote-bar');
    const pick = el('input'); pick.type = 'file'; pick.accept = 'image/png,image/jpeg,image/gif,image/webp'; pick.multiple = true; pick.hidden = true;
    const add = el('button', 'tc-link', 'Add picture'); add.type = 'button';
    const remove = el('button', 'tc-link', 'Remove note'); remove.type = 'button';
    bar.append(el('span', null, 'Your note'), add, remove, pick);
    const edit = el('div', 'tc-mynote-edit');
    edit.contentEditable = 'true';
    edit.append(...Array.from(safeAnswer(note.html || '', true).childNodes));
    const caret = () => { const sel = getSelection(); return sel.rangeCount && edit.contains(sel.anchorNode) ? sel.getRangeAt(0) : null; };
    let at = null, picking = false;
    add.onmousedown = () => { at = caret(); picking = true; };
    add.onclick = () => pick.click();
    pick.onchange = async () => { await addPictures(note, edit, Array.from(pick.files), at); pick.value = ''; picking = false; };
    pick.addEventListener('cancel', () => { picking = false; });
    remove.onclick = () => dropNote(note, box);
    edit.addEventListener('input', () => { note.html = edit.innerHTML; saveNote(note, true); });
    edit.addEventListener('blur', () => {
      note.html = edit.innerHTML;
      setTimeout(() => {
        if (picking || box.contains(document.activeElement) || !box.isConnected) return;
        if (!squash(edit.textContent) && !edit.querySelector('img')) dropNote(note, box);
        else saveNote(note);
      }, 250);
    });
    edit.addEventListener('paste', (e) => {
      e.preventDefault();
      const files = Array.from(e.clipboardData.files || []);
      if (files.length) addPictures(note, edit, files, caret());
      else document.execCommand('insertText', false, e.clipboardData.getData('text/plain'));
    });
    edit.addEventListener('dragover', (e) => { if (e.dataTransfer.types.includes('Files')) e.preventDefault(); });
    edit.addEventListener('drop', (e) => {
      const files = Array.from(e.dataTransfer.files || []);
      if (!files.length) return;
      e.preventDefault();
      addPictures(note, edit, files, null);
    });
    edit.addEventListener('click', (e) => {
      edit.querySelectorAll('img.tc-picked').forEach((i) => i.classList.remove('tc-picked'));
      imgX.style.display = 'none';
      if (e.target.localName !== 'img') return;
      e.target.classList.add('tc-picked');
      const r = e.target.getBoundingClientRect();
      imgX.style.display = 'block';
      imgX.style.left = r.left + scrollX + 8 + 'px';
      imgX.style.top = r.top + scrollY + 8 + 'px';
      imgX.onclick = () => {
        e.target.remove();
        imgX.style.display = 'none';
        note.html = edit.innerHTML;
        saveNote(note);
      };
    });
    box.append(bar, edit);
    return box;
  }
  function writeNote(block) {
    const scope = scopeOf(block);
    const note = { within: scope === root ? '' : scope.dataset.key, block: blocks(scope).indexOf(block),
      context: squash(block.textContent).slice(0, 80), html: '' };
    notes.push(note);
    const box = noteBox(note);
    let after = outerBlock(block);
    while (after.nextElementSibling && after.nextElementSibling.matches('.tc-merged, .tc-mynote')) after = after.nextElementSibling;
    after.after(box);
    box.querySelector('.tc-mynote-edit').focus();
  }
  async function merge(id, index, parts) {
    const data = await post('merge', { thread: id, message: index, parts });
    if (!data.thread) return;
    threads = threads.map((t) => (t.id === id ? data.thread : t));
    remark();
    render();
    const box = parts.length && root.querySelector(`.tc-merged[data-key="${id}:${index}"]`);
    if (box) {
      setShut(box, false);
      openAround(box);
      box.scrollIntoView({ behavior: 'smooth', block: 'center' });
      box.classList.add('tc-live');
      setTimeout(() => box.classList.remove('tc-live'), 1800);
    }
  }

  /* ---------- answers: only safe HTML goes into the page ---------- */
  const KEEP = new Set(('p ul ol li strong b em i a code pre sup sub br hr span div h3 h4 h5 table thead tbody tr th td figure ' +
    'figcaption dl dt dd blockquote small svg g path rect circle ellipse line polyline polygon text tspan defs marker ' +
    'lineargradient radialgradient stop title desc animate animatetransform animatemotion set clippath pattern use mpath textpath').split(' '));
  const DROP = new Set('script style iframe object embed foreignobject link meta form input button textarea select img image video audio base'.split(' '));
  let answerCount = 0;
  function safeAnswer(html, own) {
    const doc = new DOMParser().parseFromString('<body>' + html, 'text/html');
    const prefix = 'tc' + (++answerCount) + '-';
    for (const node of Array.from(doc.body.querySelectorAll('*'))) {
      const name = node.localName.toLowerCase();
      if (own && name === 'img') {
        // In the learner's own note: only a picture this server stored.
        const src = node.getAttribute('src') || '';
        if (!/^\/comments\/images\/[\w.-]+$/.test(src)) { node.remove(); continue; }
        for (const attr of Array.from(node.attributes)) if (attr.name !== 'src' && attr.name !== 'alt') node.removeAttribute(attr.name);
        continue;
      }
      if (DROP.has(name)) { node.remove(); continue; }
      if (!KEEP.has(name) && !(own && name === 'u')) { node.replaceWith(...node.childNodes); continue; }
      if (/^(animate|set)/.test(name) && /href/i.test(node.getAttribute('attributeName') || '')) { node.remove(); continue; }
      for (const attr of Array.from(node.attributes)) {
        const key = attr.name.toLowerCase(), value = attr.value.trim();
        const link = key === 'href' || key === 'xlink:href' || key === 'src';
        if (key.startsWith('on') || (key === 'style' && /url\(|expression|@import/i.test(value)) ||
            (link && !/^(https?:|mailto:|#)/i.test(value)) || (link && name === 'use' && !value.startsWith('#'))) {
          node.removeAttribute(attr.name);
        }
      }
      if (name === 'a') { node.setAttribute('target', '_blank'); node.setAttribute('rel', 'noopener noreferrer'); }
      if (name === 'svg') { node.removeAttribute('width'); node.removeAttribute('height'); }
    }
    // Give ids a prefix of their own so two answers' arrowheads never clash.
    const ids = Array.from(doc.body.querySelectorAll('[id]')).map((n) => n.id);
    for (const node of doc.body.querySelectorAll('*')) {
      if (node.id) node.id = prefix + node.id;
      for (const attr of Array.from(node.attributes)) {
        let value = attr.value;
        for (const id of ids) {
          if (value === '#' + id) value = '#' + prefix + id;
          value = value.split('url(#' + id + ')').join('url(#' + prefix + id + ')');
        }
        if (value !== attr.value) node.setAttribute(attr.name, value);
      }
    }
    const box = el('div', 'tc-answer');
    box.append(...Array.from(doc.body.childNodes).map((n) => document.importNode(n, true)));
    return box;
  }

  /* ---------- the panel ---------- */
  const panel = el('aside', 'tc-ui'); panel.id = 'tc-panel';
  const head = el('div'); head.id = 'tc-head';
  const title = el('b', null, 'Questions');
  const askAny = el('button', 'tc-btn', 'Ask a question');
  const close = el('button', 'tc-x', '×'); close.title = 'Hide questions';
  head.append(title, askAny, close);
  const list = el('div'); list.id = 'tc-list';
  const grip = el('div'); grip.id = 'tc-grip'; grip.title = 'Drag to make this wider or narrower';
  panel.append(grip, head, list);
  const fab = el('button', 'tc-ui'); fab.id = 'tc-fab';
  const selBtn = el('button', 'tc-ui', 'Ask about this'); selBtn.id = 'tc-sel';
  const plus = el('button', 'tc-ui', '+'); plus.id = 'tc-plus'; plus.title = 'Ask about this part';
  const pen = el('button', 'tc-ui', '✎'); pen.id = 'tc-pen'; pen.title = 'Write your own note under this part';
  const imgX = el('button', 'tc-ui', 'Remove picture'); imgX.id = 'tc-imgx';
  const toast = el('button', 'tc-ui'); toast.id = 'tc-toast';
  const zoom = el('div', 'tc-ui'); zoom.id = 'tc-zoom';
  const tip = el('div', 'tc-ui'); tip.id = 'tc-tip';
  document.body.append(panel, fab, selBtn, plus, pen, imgX, toast, zoom, tip);

  const setWidth = (px) => {
    const width = Math.round(Math.max(300, Math.min(px, innerWidth * 0.75)));
    document.documentElement.style.setProperty('--tc-w', width + 'px');
    return width;
  };
  try { const kept = Number(localStorage.getItem('tc-width')); if (kept) setWidth(kept); } catch (e) { /* private mode */ }
  grip.addEventListener('pointerdown', (e) => {
    e.preventDefault();
    grip.setPointerCapture(e.pointerId);
    document.documentElement.classList.add('tc-dragging');
    let width = 0;
    const move = (ev) => { width = setWidth(innerWidth - ev.clientX); };
    const stop = () => {
      grip.removeEventListener('pointermove', move);
      document.documentElement.classList.remove('tc-dragging');
      if (width) { try { localStorage.setItem('tc-width', String(width)); } catch (err) { /* private mode */ } }
    };
    grip.addEventListener('pointermove', move);
    grip.addEventListener('pointerup', stop, { once: true });
    grip.addEventListener('pointercancel', stop, { once: true });
  });

  document.addEventListener('mouseover', (e) => {
    const word = e.target.closest ? e.target.closest('.tc-term, [data-def], dfn, b, strong, a[href*="glossary"]') : null;
    const entry = word && (word.dataset.def ? { term: squash(word.textContent), meaning: word.dataset.def } : lookup(word.textContent));
    if (!entry) { tip.style.display = 'none'; return; }
    tip.replaceChildren(el('b', null, entry.term), el('span', null, entry.meaning));
    tip.style.display = 'block';
    const box = word.getBoundingClientRect();
    tip.style.left = Math.max(8, Math.min(box.left + scrollX, scrollX + innerWidth - tip.offsetWidth - 8)) + 'px';
    tip.style.top = box.bottom + scrollY + 6 + 'px';
  });

  let threads = [];
  let draft = null;
  const cards = new Map();
  const unseen = new Set();
  let composer = null;

  const setOpen = (open) => {
    document.documentElement.classList.toggle('tc-open', open);
    try { localStorage.setItem('tc-open', open ? '1' : '0'); } catch (e) { /* private mode */ }
    if (open) { unseen.clear(); }
    paintFab();
  };
  function paintFab() {
    const working = threads.filter((t) => t.status === 'working').length;
    const count = threads.filter((t) => !t.hidden).length;
    fab.textContent = unseen.size ? `Answer ready (${unseen.size})` : working ? `Answering ${working}…` : count ? `Questions (${count})` : 'Ask a question';
    fab.classList.toggle('tc-pulse', unseen.size > 0);
    title.textContent = count ? `Questions (${count})` : 'Questions';
  }

  async function post(path, body) {
    const reply = await fetch(API + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ page: PAGE, ...body }) });
    return reply.json();
  }
  async function ask(body) {
    const data = await post('ask', body);
    if (data.thread) {
      const at = threads.findIndex((t) => t.id === data.thread.id);
      if (at >= 0) threads[at] = data.thread; else { threads.push(data.thread); remark(); }
      render();
      poll();
    }
    return data;
  }

  function askForm(placeholder, chips, send, cancel) {
    const form = el('form', 'tc-form');
    const box = el('textarea'); box.rows = 2; box.placeholder = placeholder;
    const row = el('div', 'tc-row');
    const go = el('button', 'tc-btn tc-main', 'Ask'); go.type = 'submit';
    const submit = (text) => { text = (text || '').trim(); if (text) send(text); };
    for (const chip of chips) {
      const b = el('button', 'tc-chip', chip); b.type = 'button';
      b.onclick = () => submit(chip);
      row.append(b);
    }
    const spacer = el('span'); spacer.style.flex = '1';
    row.append(spacer);
    if (cancel) { const c = el('button', 'tc-link', 'Cancel'); c.type = 'button'; c.onclick = cancel; row.append(c); }
    row.append(go);
    form.append(box, row);
    form.onsubmit = (e) => { e.preventDefault(); submit(box.value); };
    box.onkeydown = (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); submit(box.value); } };
    form.box = box;
    return form;
  }

  function quoteButton(thread) {
    const text = thread.quote || (thread.block != null && thread.block >= 0 ? thread.context : '');
    if (!text) return el('div', 'tc-quote tc-whole', 'About the whole lesson');
    const b = el('button', 'tc-quote', '“' + (text.length > 180 ? text.slice(0, 180) + '…' : text) + '”');
    b.type = 'button'; b.title = 'Show this in the lesson';
    b.onclick = () => { if (thread.id) flashAnchor(thread.id); };
    return b;
  }
  function flashAnchor(id) {
    const marks = root.querySelectorAll(`[data-tc~="${id}"]`);
    if (!marks.length) return;
    openAround(marks[0]);
    marks[0].scrollIntoView({ behavior: 'smooth', block: 'center' });
    marks.forEach((m) => m.classList.add('tc-live'));
    setTimeout(() => marks.forEach((m) => m.classList.remove('tc-live')), 1600);
  }
  function focusCard(id) {
    setOpen(true);
    const card = cards.get(id);
    if (!card) return;
    card.node.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    card.node.classList.add('tc-focus');
    card.node.classList.remove('tc-new');
    setTimeout(() => card.node.classList.remove('tc-focus'), 1600);
  }

  function buildCard(thread, typed) {
    const card = el('article', 'tc-card');
    let choices = null;
    card.append(quoteButton(thread));
    thread.messages.forEach((message, index) => {
      if (message.role === 'learner') { card.append(el('div', 'tc-me', message.text)); return; }
      const box = safeAnswer(message.html || '');
      if (message.ask) {
        // The teacher is asking what exactly is unclear: its choices become buttons under the reply box.
        const last = index === thread.messages.length - 1;
        const picks = Array.from(box.querySelectorAll('ul.choices li')).map((li) => squash(li.textContent)).filter(Boolean);
        box.querySelectorAll('ul.choices').forEach((n) => n.remove());
        if (last) choices = picks;
        box.classList.add('tc-asking');
        decorateTerms(box, false);
        card.append(box);
        return;
      }
      const merged = new Set(message.merged || []);
      const pieces = Array.from(box.children);
      pieces.forEach((piece, i) => { if (merged.has(i)) piece.remove(); else piece.dataset.piece = i; });
      decorateTerms(box, false);
      card.append(box);
      if (merged.size) {
        const note = el('div', 'tc-note');
        const show = el('button', 'tc-link', 'Show it'); show.type = 'button';
        show.onclick = () => {
          const there = root.querySelector(`.tc-merged[data-tcm="${thread.id}"]`);
          if (there) { openAround(there); there.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
        };
        const back = el('button', 'tc-link', 'Move back here'); back.type = 'button';
        back.onclick = () => merge(thread.id, index, []);
        note.append(el('span', null, merged.size >= pieces.length ? 'This answer is in the lesson.'
          : `${merged.size} part${merged.size > 1 ? 's' : ''} of this answer ${merged.size > 1 ? 'are' : 'is'} in the lesson.`), show, back);
        card.append(note);
      }
      if (thread.status !== 'working' && pieces.length > merged.size) card.append(mergeRow(thread, index, box));
    });
    if (thread.status === 'working') {
      const line = el('div', 'tc-working');
      line.append(el('span', 'tc-spin'), el('span', null, (thread.progress || 'Working') + '… keep reading, the answer will appear here.'));
      card.append(line);
    } else if (thread.status === 'error') {
      card.append(el('div', 'tc-error', 'No answer came back. ' + (thread.progress || '')));
      const again = el('button', 'tc-btn', 'Try again'); again.type = 'button';
      again.onclick = () => ask({ thread: thread.id, retry: true });
      card.append(again);
    } else {
      const form = choices
        ? askForm('Answer in your own words, or press one…', choices.concat(['Just answer now']), (text) => ask({ thread: thread.id, text }))
        : askForm('Reply, or ask for a visual…', ['Show me a visual', 'Explain it more simply', 'Give me an example'],
          (text) => ask({ thread: thread.id, text }));
      form.box.rows = 1;
      form.box.value = typed || '';
      card.append(form);
    }
    const foot = el('div', 'tc-foot');
    const remove = el('button', 'tc-link', 'Remove'); remove.type = 'button';
    remove.onclick = async () => {
      const kept = (await post('delete', { thread: thread.id })).thread;
      threads = kept ? threads.map((t) => (t.id === thread.id ? kept : t)) : threads.filter((t) => t.id !== thread.id);
      remark(); render();
    };
    foot.append(remove);
    card.append(foot);
    card.onmouseenter = () => card.classList.remove('tc-new');
    return card;
  }

  function mergeRow(thread, index, box) {
    const row = el('div', 'tc-row tc-mergerow');
    const already = thread.messages[index].merged || [];
    const whole = el('button', 'tc-btn', already.length ? 'Add the rest to the lesson' : 'Add to lesson'); whole.type = 'button';
    const some = el('button', 'tc-btn', 'Add part of it…'); some.type = 'button';
    const hint = el('span', 'tc-pickhint', 'Click each part you want in the lesson.');
    const cancel = el('button', 'tc-link', 'Cancel'); cancel.type = 'button';
    const addPicked = el('button', 'tc-btn tc-main', 'Add selected'); addPicked.type = 'button';
    const numbers = (nodes) => Array.from(nodes).map((n) => Number(n.dataset.piece));
    const picking = (on) => {
      box.classList.toggle('tc-picking', on);
      box.querySelectorAll(':scope > .tc-picked').forEach((n) => n.classList.remove('tc-picked'));
      addPicked.disabled = true;
      row.replaceChildren(...(on ? [hint, cancel, addPicked] : box.children.length > 1 ? [whole, some] : [whole]));
    };
    whole.onclick = () => merge(thread.id, index, already.concat(numbers(box.children)));
    some.onclick = () => picking(true);
    cancel.onclick = () => picking(false);
    addPicked.onclick = () => merge(thread.id, index, already.concat(numbers(box.querySelectorAll(':scope > .tc-picked'))));
    box.addEventListener('click', (e) => {
      if (!box.classList.contains('tc-picking')) return;
      const piece = Array.from(box.children).find((child) => child.contains(e.target));
      if (!piece) return;
      e.preventDefault();
      e.stopPropagation();
      piece.classList.toggle('tc-picked');
      addPicked.disabled = !box.querySelector(':scope > .tc-picked');
    }, true);
    picking(false);
    return row;
  }

  function render() {
    const top = (t) => { const a = anchorOf(t.id); return a ? a.getBoundingClientRect().top + scrollY : Infinity; };
    const typing = list.contains(document.activeElement) && document.activeElement.localName === 'textarea' ? document.activeElement : null;
    const typingIn = typing && (composer && composer.contains(typing) ? 'composer' : (Array.from(cards).find(([, c]) => c.node.contains(typing)) || [])[0]);
    const caret = typing && [typing.selectionStart, typing.selectionEnd];
    const ordered = threads.filter((t) => !t.hidden).map((t) => [top(t), t]).sort((x, y) => x[0] - y[0] || (x[1].created < y[1].created ? -1 : 1)).map((x) => x[1]);
    for (const [id, card] of cards) if (!ordered.some((t) => t.id === id)) { card.node.remove(); cards.delete(id); }
    for (const thread of ordered) {
      const sig = [thread.status, thread.progress, thread.messages.map((m) => (m.merged || []).join('.')).join(',')].join('|');
      const had = cards.get(thread.id);
      if (!had || had.sig !== sig) {
        const typedBox = had && had.node.querySelector('textarea');
        const node = buildCard(thread, typedBox ? typedBox.value : '');
        if (had) { if (had.node.classList.contains('tc-new')) node.classList.add('tc-new'); had.node.replaceWith(node); }
        cards.set(thread.id, { node, sig });
      }
    }
    let hint = list.querySelector('.tc-hint');
    if (!ordered.length && !composer) {
      if (!hint) list.append(el('div', 'tc-hint', 'Highlight any words in the lesson, or press the + beside a part, and ask. The answer is worked out here while you keep reading.'));
    } else if (hint) hint.remove();
    // Move a card only when the order changed: moving one takes the cursor out of its box.
    const want = (composer ? [composer] : []).concat(ordered.map((t) => cards.get(t.id).node));
    const have = Array.from(list.children).filter((n) => !n.classList.contains('tc-hint'));
    if (want.length !== have.length || want.some((n, i) => n !== have[i])) list.append(...want);
    const box = typingIn && (typingIn === 'composer' ? composer : (cards.get(typingIn) || {}).node);
    const again = box && box.querySelector('textarea');
    if (again && document.activeElement !== again) {
      again.focus({ preventScroll: true });
      again.setSelectionRange(caret[0], caret[1]);
    }
    paintFab();
  }

  const CONFUSED = 'I’m confused by this';
  function openComposer(next) {
    draft = next;
    if (composer) composer.remove();
    composer = el('article', 'tc-card tc-composer');
    composer.append(quoteButton({ quote: draft.quote, block: draft.block, context: draft.context }));
    const anchored = draft.quote || draft.block != null;
    const cancel = () => { composer.remove(); composer = null; draft = null; render(); };
    const form = askForm(anchored ? 'What is confusing here? Or ask for a visual…' : 'Ask anything about this lesson…',
      anchored ? [CONFUSED, 'Show me a visual of this'] : [],
      async (text) => { const body = { ...draft, text, grill: text === CONFUSED }; cancel(); await ask(body); }, cancel);
    composer.append(form);
    setOpen(true);
    render();
    list.scrollTop = 0;
    form.box.focus({ preventScroll: true });
  }

  /* ---------- asking from the lesson ---------- */
  let pending = null;
  document.addEventListener('mouseup', (e) => {
    if (e.target.closest && e.target.closest('.tc-ui')) return;
    setTimeout(() => {
      pending = selectionDraft();
      if (!pending) { selBtn.style.display = 'none'; return; }
      const box = getSelection().getRangeAt(0).getBoundingClientRect();
      selBtn.style.display = 'block';
      selBtn.style.left = Math.max(8, Math.min(box.left + scrollX, scrollX + innerWidth - 150)) + 'px';
      selBtn.style.top = box.bottom + scrollY + 8 + 'px';
    }, 0);
  });
  selBtn.onmousedown = (e) => e.preventDefault();
  selBtn.onclick = () => { selBtn.style.display = 'none'; if (pending) openComposer(pending); getSelection().removeAllRanges(); };

  let hovered = null, hideTimer = 0;
  root.addEventListener('mousemove', (e) => {
    const block = e.target.closest ? e.target.closest(BLOCKS) : null;
    if (!block || block.closest('.tc-ui, .tc-skip') || block === hovered) return;
    hovered = block;
    clearTimeout(hideTimer);
    const box = block.getBoundingClientRect();
    plus.style.display = 'block';
    plus.style.left = Math.max(32, box.left + scrollX - 32) + 'px';
    plus.style.top = box.top + scrollY + 2 + 'px';
    pen.style.display = 'block';
    pen.style.left = Math.max(4, box.left + scrollX - 60) + 'px';
    pen.style.top = plus.style.top;
  });
  const hidePlus = () => { hideTimer = setTimeout(() => { plus.style.display = 'none'; pen.style.display = 'none'; hovered = null; }, 700); };
  pen.onmouseenter = () => clearTimeout(hideTimer);
  pen.onmouseleave = hidePlus;
  pen.onclick = () => { if (hovered) writeNote(hovered); };
  root.addEventListener('mouseleave', hidePlus);
  plus.onmouseenter = () => clearTimeout(hideTimer);
  plus.onmouseleave = hidePlus;
  plus.onclick = () => { if (hovered) openComposer(blockDraft(hovered)); };

  root.addEventListener('click', (e) => {
    const mark = e.target.closest ? e.target.closest('[data-tc]') : null;
    if (!mark || !getSelection().isCollapsed) return;
    const ids = mark.dataset.tc.split(' ');
    const open = ids.find((id) => cards.has(id));
    if (open) return focusCard(open);
    // Its question was removed: show the part of the answer that stayed in the lesson.
    const added = ids.map((id) => root.querySelector(`.tc-merged[data-tcm="${id}"]`)).find(Boolean);
    if (!added) return;
    openAround(added);
    added.scrollIntoView({ behavior: 'smooth', block: 'center' });
    added.classList.add('tc-live');
    setTimeout(() => added.classList.remove('tc-live'), 1800);
  });
  askAny.onclick = () => openComposer({ quote: '', context: '', heading: '' });
  close.onclick = () => setOpen(false);
  fab.onclick = () => {
    const first = unseen.values().next().value;
    setOpen(true);
    if (first) focusCard(first); else if (!threads.length) openComposer({ quote: '', context: '', heading: '' });
  };
  toast.onclick = () => { toast.style.display = 'none'; if (toast.dataset.id) focusCard(toast.dataset.id); };
  list.addEventListener('click', (e) => {
    const figure = e.target.closest ? e.target.closest('.tc-answer figure') : null;
    if (!figure || e.target.closest('a')) return;
    const frame = el('div');
    frame.append(figure.cloneNode(true));
    zoom.replaceChildren(frame);
    zoom.style.display = 'flex';
  });
  zoom.onclick = () => { zoom.style.display = 'none'; };
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') zoom.style.display = 'none'; });

  /* ---------- keeping up with the answers ---------- */
  let timer = 0;
  async function refresh() {
    const reply = await fetch(API + 'threads?page=' + encodeURIComponent(PAGE));
    const data = await reply.json();
    const next = data.threads || [];
    if (!notesLoaded) { notes = data.notes || []; notesLoaded = true; }
    const before = new Map(threads.map((t) => [t.id, t.status]));
    const changedSet = next.length !== threads.length || next.some((t) => !before.has(t.id));
    threads = next;
    if (changedSet || !placed) { remark(); placed = true; }
    render();
    for (const thread of threads) {
      if (before.get(thread.id) === 'working' && thread.status === 'done') {
        const card = cards.get(thread.id);
        if (card) card.node.classList.add('tc-new');
        if (!document.documentElement.classList.contains('tc-open')) unseen.add(thread.id);
        const asked = thread.messages.filter((m) => m.role === 'learner').pop();
        const wants = (thread.messages[thread.messages.length - 1] || {}).ask;
        toast.textContent = wants ? 'The teacher has a question for you' : 'Answer ready: ' + ((asked && asked.text) || '').slice(0, 60);
        toast.dataset.id = thread.id;
        toast.style.display = 'block';
        setTimeout(() => { if (toast.dataset.id === thread.id) toast.style.display = 'none'; }, 9000);
      }
    }
    paintFab();
  }
  function poll() {
    clearTimeout(timer);
    if (!threads.some((t) => t.status === 'working')) return;
    timer = setTimeout(async () => { try { await refresh(); } catch (e) { /* server away: try again */ } poll(); }, 1200);
  }

  let startOpen = true;
  try { startOpen = localStorage.getItem('tc-open') !== '0'; } catch (e) { /* private mode */ }
  loadGlossary().catch(() => {}).then(() => { decorateTerms(root, true); return refresh(); }).then(() => { setOpen(startOpen && (threads.length > 0 || innerWidth >= 1100)); poll(); }).catch(() => setOpen(false));
})();
