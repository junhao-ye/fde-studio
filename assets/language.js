// Search indexes are stored in Simplified Chinese, regardless of display language.
(() => {
  const han = /[\u3400-\u9fff]/;
  let simplify;
  window.fdeQuery = value => {
    if (!han.test(value) || !window.OpenCC) return value;
    simplify ??= OpenCC.Converter({ from: 'tw', to: 'cn' });
    return simplify(value);
  };

  document.addEventListener('DOMContentLoaded', () => {
    if (!window.OpenCC) return;
    const key = 'fde.language';
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'language-switch';
    button.translate = false;
    document.querySelector('.header-links').append(button);

    const attributes = ['title', 'alt', 'aria-label', 'placeholder'];
    const excluded = 'script, style, noscript, code:not(.language-text), pre:not(.scene-prompt-text, .code-block), textarea, [translate="no"]';
    const originals = new WeakMap();
    let traditional;
    let convert;

    // Keep exact source strings. Two different characters may share a traditional form.
    function update(node) {
      if (!node) return;
      const value = node.nodeValue;
      const saved = originals.get(node);
      if (!traditional) {
        if (saved && value === saved.output) node.nodeValue = saved.source;
        originals.delete(node);
        return;
      }
      if (!han.test(value) || value === saved?.output) return;
      const output = convert(value);
      if (output !== value) {
        originals.set(node, { source: value, output });
        node.nodeValue = output;
      }
    }

    function translate(node) {
      if (node.nodeType === Node.TEXT_NODE) return update(node);
      if (node.nodeType !== Node.ELEMENT_NODE || node.matches(excluded)) return;
      for (const name of attributes) update(node.getAttributeNode(name));
      for (const child of node.childNodes) translate(child);
    }

    // Filtered courses, transcripts and quiz answers are rendered after page load.
    const observer = new MutationObserver(records => {
      for (const change of records) {
        const target = change.target;
        const parent = target.nodeType === Node.TEXT_NODE ? target.parentElement : target;
        if (!parent?.isConnected || parent.closest(excluded)) continue;
        if (change.type === 'attributes') update(target.getAttributeNode(change.attributeName));
        else if (change.type === 'characterData') update(target);
        else for (const child of change.addedNodes) translate(child);
      }
    });

    function display(useTraditional) {
      if (traditional === useTraditional) return;
      observer.disconnect();
      const initial = traditional === undefined;
      traditional = useTraditional;
      document.documentElement.lang = traditional ? 'zh-TW' : 'zh-CN';
      button.textContent = traditional ? '简体' : '繁體';
      button.lang = traditional ? 'zh-CN' : 'zh-TW';
      button.title = traditional ? '切換到简体中文' : '切换到繁體中文';
      button.setAttribute('aria-label', button.title);
      if (traditional) convert ??= OpenCC.Converter({ from: 'cn', to: 'tw' });
      if (traditional || !initial) {
        translate(document.querySelector('title'));
        translate(document.body);
      }
      if (traditional) observer.observe(document.body, {
        subtree: true, childList: true, characterData: true, attributeFilter: attributes
      });
    }

    function restore() {
      let saved;
      try { saved = localStorage.getItem(key); }
      catch { /* Storage may be disabled in a local preview. */ }
      display(saved === 'zh-TW');
    }
    button.addEventListener('click', () => {
      display(!traditional);
      try { localStorage.setItem(key, document.documentElement.lang); }
      catch { /* The current page remains usable with storage disabled. */ }
    });
    window.addEventListener('pageshow', event => { if (event.persisted) restore(); });
    window.addEventListener('storage', event => { if (event.key === key) restore(); });
    restore();
  });
})();
