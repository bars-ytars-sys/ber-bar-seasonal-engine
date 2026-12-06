(() => {
 const root=document.getElementById('br-samovar-programs');
 const button=root?.querySelector('[data-pick]'),programs=root?.querySelector('.to-pick');
 if(!button||!programs)return;
 button.addEventListener('click',()=>{programs.hidden=!programs.hidden;button.setAttribute('aria-expanded',String(!programs.hidden));});
})();
