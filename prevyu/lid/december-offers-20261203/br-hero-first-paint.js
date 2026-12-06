(() => {
  'use strict';
  document.documentElement.classList.add('br-hero-loading');
  const selector='#br-home-start .brx__slide[data-k="house"] img';
  const ready=image=>{
    if(image instanceof HTMLImageElement&&image.matches(selector)&&image.complete&&image.naturalWidth>0) image.setAttribute('data-br-hero-ready','');
  };
  document.addEventListener('load',event=>ready(event.target),true);
  document.addEventListener('DOMContentLoaded',()=>ready(document.querySelector(selector)),{once:true});
})();
