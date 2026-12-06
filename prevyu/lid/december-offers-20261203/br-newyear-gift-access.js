/* Nonvisual integration only: the Claude prototype artwork and animation stay intact. */
(() => {
  const gift = document.getElementById('brg');
  if (!gift) return;
  const closed = gift.querySelector('.brg__closed');
  const opened = gift.querySelector('.brg__open');
  const button = gift.querySelector('button');
  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  function sync() {
    const isOpen = gift.classList.contains('is-open');
    opened.inert = !isOpen;
    opened.setAttribute('aria-hidden',String(!isOpen));
    closed.inert = isOpen;
    closed.setAttribute('aria-hidden',String(isOpen));
    button.setAttribute('aria-expanded',String(isOpen));
  }
  if (reduced.matches) gift.classList.add('is-open');
  sync();
  new MutationObserver(sync).observe(gift,{attributes:true,attributeFilter:['class']});
  button.addEventListener('click',() => {
    sync();
    if (reduced.matches) opened.querySelector('a').focus({preventScroll:true});
  });
})();
