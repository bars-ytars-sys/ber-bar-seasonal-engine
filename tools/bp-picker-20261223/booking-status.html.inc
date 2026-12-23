<section id="bp-frame-area" aria-label="Выбор дат и дома">
  <div class="bp-progress">
    <p role="status">Загружаем даты и цены…</p>
    <a hidden href="https://barskie-polya.ru/booking">Открыть бронирование на сайте БП</a>
    <div class="bp-skel" aria-hidden="true"><i></i><i></i><i></i></div>
  </div>
  <script>
  (()=>{
    const area=document.getElementById('bp-frame-area');
    const status=area.querySelector('.bp-progress'), link=status.querySelector('a');
    link.search=location.search;
    const fallback=setTimeout(()=>{
      status.querySelector('p').textContent='Бронирование загружается дольше обычного.';
      status.querySelector('.bp-skel').remove();
      status.style.position='relative';
      link.hidden=false;
    },9500);
    function ready(){
      clearTimeout(fallback);
      status.remove();
      window.removeEventListener('message',onMessage);
    }
    function onMessage(e){
      if(e.origin==='https://reservationsteps.ru' && e.source && e.source===area.querySelector('#booking_iframe_iframe')?.contentWindow && e.data?.event==='bnovobook_signal') ready();
    }
    window.addEventListener('message',onMessage);
  })()
  </script>
