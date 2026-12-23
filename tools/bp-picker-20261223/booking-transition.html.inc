<link rel="preconnect" href="https://widget.reservationsteps.ru">
<link rel="preconnect" href="https://reservationsteps.ru">
<link rel="prefetch" href="./booking/?scroll_to_rooms=0" as="document">
<link rel="prefetch" href="https://widget.reservationsteps.ru/iframe/library/dist/booking_iframe.js" as="script">
<style>
#rec1185050691 a[data-bp-opening],#bb-stay a[data-bp-opening] { cursor:progress; }
#rec1185050691 a[data-bp-opening] .tn-atom__button-content,
#bb-stay a[data-bp-opening] { opacity:.84; }
.bp-booking-notice { position:fixed; z-index:2147483640; top:calc(env(safe-area-inset-top,0px) + 70px); left:50%; transform:translateX(-50%); display:flex; align-items:center; gap:10px; white-space:nowrap; padding:12px 18px; border-radius:30px; background:#223d34; color:#f4ece0; box-shadow:0 3px 20px #13282245; border:1px solid #efbc8c80; font:400 15px/1.3 BPProductionRubik,Rubik,Arial,sans-serif; pointer-events:none; }
.bp-booking-notice::before { content:""; width:14px; height:14px; border-radius:50%; border:2px solid #efbc8c50; border-top-color:#efbc8c; animation:bp-booking-spin .8s linear infinite; }
@keyframes bp-booking-spin { to { transform:rotate(360deg) } }
@media(prefers-reduced-motion:reduce){.bp-booking-notice::before{animation:none}}
</style>
<script>
(()=>{
  let pending, notice, timer;
  function reset(){
    clearTimeout(timer);
    pending?.removeAttribute('data-bp-opening');
    notice?.remove();
    pending=notice=null;
  }
  window.addEventListener('pageshow',reset);
  window.addEventListener('pagehide',reset);
  window.addEventListener('click',event=>{
    const a=event.target.closest?.('a[data-bp-booking],a.demo-ny-mobile-book,#bb-stay a[data-checkout]');
    if(!a || !a.href || a.origin!==location.origin || a.pathname!==new URL('./booking/',location.href).pathname ||
       event.defaultPrevented || event.button!==0 || event.metaKey || event.ctrlKey || event.shiftKey ||
       event.altKey || a.target && a.target!=='_self' || a.hasAttribute('download'))return;
    if(pending?.href===a.href){
      event.preventDefault();
      event.stopImmediatePropagation();
      return;
    }
    reset();
    pending=a;
    a.setAttribute('data-bp-opening','');
    notice=document.createElement('div');
    notice.setAttribute('role','status');
    notice.className='bp-booking-notice';
    notice.textContent='Открываем бронирование…';
    document.body.append(notice);
    timer=setTimeout(reset,6000);
  },true);
})();
</script>
