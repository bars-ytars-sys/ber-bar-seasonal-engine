
(function(){
  var g=document.getElementById('brg'),b=g.querySelector('.brg__btn'),c=g.querySelector('.brg__conf');
  var cols=['#2cd5a0','#17503f','#ffffff','#f3c969','#9be7cb'];
  for(var i=0;i<18;i++){var e=document.createElement('i'),a=Math.PI*2*i/18+(i%2?.2:-.2),d=120+(i%3)*50;
    e.style.cssText='background:'+cols[i%5]+';--x:'+Math.round(Math.cos(a)*d)+'px;--y:'+Math.round(Math.sin(a)*d-40)+'px;--r:'+(i*47%360)+'deg;animation-delay:'+(.25+(i%4)*.03)+'s';c.appendChild(e);}
  b.addEventListener('click',function(){var r=g.querySelector('.brg__scene').getBoundingClientRect(),q=g.getBoundingClientRect();c.style.left=(r.left-q.left+r.width/2)+'px';c.style.top=(r.top-q.top+r.height*.35)+'px';g.classList.add('is-open');b.setAttribute('aria-expanded','true');
    setTimeout(function(){var a=g.querySelector('.brg__open a');a&&a.focus({preventScroll:true});},1100);});
})();
