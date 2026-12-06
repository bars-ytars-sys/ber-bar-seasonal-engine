/* Category membership is in the source HTML, not one representative per index. */
(() => {
  const root = document.querySelector('#дома [data-br-newyear-houses]');
  if (!root) return;
  const tabs = [...document.querySelectorAll('#дома [data-br-newyear-tab]')];
  const panels = [...root.querySelectorAll('[data-br-newyear-category]')];
  function choose(tab, focus = false) {
    const category = tab.dataset.brNewyearTab;
    for (const button of tabs) {
      const selected = button === tab;
      button.setAttribute('aria-selected', String(selected));
      button.tabIndex = selected ? 0 : -1;
    }
    for (const panel of panels) panel.hidden = panel.dataset.brNewyearCategory !== category;
    if (focus) tab.focus();
  }
  for (const [index, tab] of tabs.entries()) {
    tab.addEventListener('click', () => choose(tab));
    tab.addEventListener('keydown', event => {
      const keys = ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End'];
      if (!keys.includes(event.key)) return;
      event.preventDefault();
      const next = event.key === 'Home' ? 0 : event.key === 'End' ? tabs.length - 1
        : (index + (['ArrowLeft', 'ArrowUp'].includes(event.key) ? -1 : 1) + tabs.length) % tabs.length;
      choose(tabs[next], true);
    });
  }
})();
