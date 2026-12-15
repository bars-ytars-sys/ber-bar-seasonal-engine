<style>
html:has(#bp-fast[open]),body:has(#bp-fast[open]){overflow:hidden!important;overscroll-behavior:none}
#aud-pick [data-bp-fast]{cursor:pointer;appearance:none;box-sizing:border-box}
#bp-fast{
  --paper:#f4ece0;--accent:#efbc8c;--line:rgba(244,236,224,.29);--muted:#dbd0bf;
  position:fixed;inset:0;box-sizing:border-box;margin:auto;padding:0;
  width:min(464px,calc(100vw - 24px));max-width:none;max-height:calc(100vh - 24px);
  max-height:calc(100dvh - 24px);overflow:auto;overscroll-behavior:contain;
  border:1px solid var(--line);border-radius:20px;box-shadow:0 20px 72px #13282270;
  color:var(--paper);background:linear-gradient(145deg,#2f4842,#223d34 60%);color-scheme:dark;
  font:400 16px/1.35 BPProductionRubik,Rubik,Arial,sans-serif;text-align:left;
}
#bp-fast::backdrop{background:rgba(13,28,25,.73);backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px)}
#bp-fast *{box-sizing:border-box;letter-spacing:normal}
#bp-fast [hidden]{display:none!important}
#bp-fast :is(button,input){margin:0;color:inherit;font:inherit}
#bp-fast button{appearance:none;cursor:pointer;background:none;padding:0;border:0;display:inline-flex;align-items:center;justify-content:center;touch-action:manipulation}
#bp-fast :focus-visible{outline:2px solid var(--accent);outline-offset:3px}
#bp-fast :is(h2,p,form){margin:0;padding:0}
#bp-fast .sf-panel{padding:30px}
#bp-fast .sf-x{position:absolute;right:10px;top:10px;width:44px;height:44px;border-radius:50%;color:var(--paper)}
#bp-fast .sf-x:hover,#bp-fast .sf-step button:enabled:hover{background:#f4ece01c}
#bp-fast h2{color:inherit;font:300 32px/1.08 BPProductionSerif,Georgia,serif;text-transform:none;padding-right:15px;text-wrap:balance}
#bp-fast .sf-intro{font-size:15px;line-height:1.4;margin:11px 0 19px;color:var(--muted)}
#bp-fast .sf-dates{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
#bp-fast label{display:block;min-width:0;font-size:15px}
#bp-fast .sf-label{display:block;margin-bottom:7px}
#bp-fast input:not([type=checkbox]),#bp-fast .sf-step{
  display:flex;align-items:center;min-height:48px;height:48px;border:1px solid var(--line);border-radius:11px;
  min-width:0;max-width:100%;width:100%;padding:0 12px;background:#1a332d;font-size:16px;line-height:normal;
}
#bp-fast input::placeholder{color:#dbd0bfaa;opacity:1}
#bp-fast input[type=date]{-webkit-appearance:none;appearance:none;cursor:pointer;padding:0 10px;max-width:100%;position:relative}
#bp-fast input::-webkit-date-and-time-value{text-align:left;min-width:0}
#bp-fast input::-webkit-calendar-picker-indicator{cursor:pointer;padding:0;margin:0}
#bp-fast .sf-guests,#bp-fast .sf-method{display:flex;align-items:center;justify-content:space-between;margin:15px 0;gap:8px;font-size:15px}
#bp-fast .sf-step{width:calc(50% - 5px);justify-content:space-between;padding:0}
#bp-fast .sf-step button{width:46px;height:46px;border-radius:10px;color:var(--accent);font-size:24px}
#bp-fast .sf-step button:disabled{opacity:.33;cursor:default}
#bp-fast .sf-step output{font-variant-numeric:tabular-nums}
#bp-fast .sf-method{margin-bottom:8px;border-top:1px solid var(--line);padding-top:15px}
#bp-fast .sf-switch{display:flex;padding:3px;background:#1a332d;border-radius:10px}
#bp-fast .sf-switch button{font-size:14px;min-height:36px;border-radius:8px;padding:0 13px;color:var(--muted)}
#bp-fast .sf-switch button[aria-pressed=true]{color:var(--paper);background:#415e54}
#bp-fast .sf-consent{display:flex;align-items:flex-start;gap:10px;color:var(--muted);font-size:13px;line-height:1.35;cursor:pointer;margin:16px 0}
#bp-fast .sf-consent input{accent-color:#ac5d32;flex:none;width:19px;height:19px;cursor:pointer}
#bp-fast .sf-consent a{color:inherit!important;text-decoration:underline;text-underline-offset:2px}
#bp-fast .sf-submit{display:flex;width:100%;min-height:52px;padding:10px 12px;background:#ac5d32;color:#fff;border-radius:999px;font-weight:500;line-height:1.2}
#bp-fast .sf-submit:hover{background:#995d2f}
#bp-fast .sf-note{color:var(--muted);font-size:13px;text-align:center;margin-top:12px}
#bp-fast [aria-invalid=true]{outline:2px solid var(--accent);outline-offset:1px}
#bp-fast .sf-error:not(:empty){font-size:14px;color:var(--accent);margin:0 0 12px}
#bp-fast .sf-summary{background:#1a332d;border-radius:12px;padding:16px;white-space:pre-line;overflow-wrap:anywhere;line-height:1.6;margin:20px 0}
@media (max-width:480px){
  #bp-fast .sf-panel{padding:24px 18px 20px}
  #bp-fast h2{font-size:clamp(23px,6.65vw,30px);padding-right:22px}
  #bp-fast .sf-switch button{padding:0 10px}
  #bp-fast .sf-x{right:4px;top:4px}
  #bp-fast .sf-intro{margin:10px 0 16px}
}
@media (max-width:365px){
  #bp-fast .sf-panel{padding:22px 13px 15px}
  #bp-fast h2{font-size:clamp(21px,6.55vw,24px)}
  #bp-fast .sf-switch button{font-size:13px;padding:0 7px}
  #bp-fast input[type=date]{padding:0 5px;font-size:15px}
  #bp-fast .sf-dates{gap:6px}
  #bp-fast .sf-submit{font-size:15px}
}

#bp-fast .sf-field{display:block;position:relative}
#bp-fast .sf-field .sf-hint{position:absolute;inset:1px;display:flex;align-items:center;justify-content:space-between;border-radius:10px;padding:0 12px;color:#dbd0bf;font-size:15px;background:#1a332d;pointer-events:none}
#bp-fast .sf-hint svg{color:var(--accent)}
#bp-fast .sf-field input:focus-visible+.sf-hint{visibility:hidden}
#bp-fast .sf-x:focus-visible{outline-offset:-5px;outline-width:1px}
#bp-fast .sf-x:focus:not(:focus-visible){outline:0}
#bp-fast .sf-step button:focus-visible{outline-offset:-4px}
#bp-fast .sf-panel{font-synthesis:none}
#bp-fast .sf-intro{line-height:1.4;text-wrap:pretty}
#bp-fast .sf-consent span{text-wrap:pretty}
@media (max-width:365px){
  #bp-fast .sf-field .sf-hint{padding:0 8px;font-size:14px}
}
@media (max-height:660px) and (max-width:480px){
  #bp-fast .sf-panel{padding-top:17px;padding-bottom:13px}
  #bp-fast .sf-intro{margin:8px 0 12px;font-size:14px;line-height:1.3}
  #bp-fast .sf-guests,#bp-fast .sf-consent{margin:11px 0}
  #bp-fast .sf-method{margin:8px 0;padding-top:10px}
  #bp-fast .sf-note{margin-top:8px}
  #bp-fast .sf-submit{min-height:46px}
}
</style>
<dialog id="bp-fast" aria-labelledby="sf-title" lang="ru">
 <div class="sf-panel">
  <button type="button" class="sf-x" aria-label="Закрыть" autofocus><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg></button>
  <h2 id="sf-title">Подберём свободный дом за&nbsp;5&nbsp;минут</h2>
  <form id="bp-fast-form" novalidate autocomplete="off">
   <p class="sf-intro">Пришлём 2–3 варианта с ценами.<br>Отвечаем с 9:00 до 24:00.</p>
   <div class="sf-dates">
    <label><span class="sf-label">Заезд</span><span class="sf-field"><input type="date" id="sf-arrive" required><span class="sf-hint" aria-hidden="true">Выбрать<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7.5 3v4M16.5 3v4M3 10h18"/></svg></span></span></label>
    <label><span class="sf-label">Выезд</span><span class="sf-field"><input type="date" id="sf-leave" required><span class="sf-hint" aria-hidden="true">Выбрать<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7.5 3v4M16.5 3v4M3 10h18"/></svg></span></span></label>
   </div>
   <div class="sf-guests"><span id="sf-howmany">Гости</span>
    <div class="sf-step" role="group" aria-labelledby="sf-howmany">
     <button type="button" aria-label="Уменьшить число гостей" data-step="-1">−</button>
     <output id="sf-count" aria-live="polite" aria-label="Количество гостей">2</output>
     <button type="button" aria-label="Увеличить число гостей" data-step="1">+</button>
    </div>
   </div>
   <div class="sf-method"><span id="sf-to">Куда прислать?</span>
    <div class="sf-switch" role="group" aria-labelledby="sf-to">
     <button type="button" data-way="tel" aria-pressed="true">Телефон</button>
     <button type="button" data-way="tg" aria-pressed="false">Telegram</button>
    </div>
   </div>
   <input id="sf-contact" type="tel" inputmode="tel" placeholder="+7 (___) ___-__-__" aria-label="Номер телефона" maxlength="32" required autocapitalize="off" spellcheck="false">
   <label class="sf-consent"><input type="checkbox" id="sf-ok" required><span>Даю согласие на <a href="https://barskie-polya.ru/privacy" target="_blank" rel="noopener noreferrer">обработку персональных данных</a></span></label>
   <p class="sf-error" role="alert" id="sf-error"></p>
   <button type="submit" class="sf-submit">Получить варианты с ценами</button>
   <p class="sf-note">Демо · Данные не отправляются</p>
  </form>
  <div id="sf-preview" hidden>
   <div class="sf-summary" id="sf-summary"></div>
   <p class="sf-intro">Это демо. Менеджер не получит заявку.</p>
   <button type="button" class="sf-submit" id="sf-edit">Изменить данные</button>
  </div>
 </div>
</dialog>
<script>
(() => {
 'use strict';
 const dialog=document.querySelector('#bp-fast'), q=s=>dialog.querySelector(s);
 const form=q('form'), arrive=q('#sf-arrive'), leave=q('#sf-leave'), contact=q('#sf-contact'), guests=q('#sf-count'), consent=q('#sf-ok');
 const title=q('h2'), initial=title.textContent, preview=q('#sf-preview'), error=q('#sf-error');
 const today=()=>new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Moscow',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
 const nextDay=s=>new Date(Date.parse(s+'T00:00:00Z')+86400000).toISOString().slice(0,10);
 function labels(){for(const el of [arrive,leave])el.nextElementSibling.hidden=!!el.value}
 for(const el of [arrive,leave]){
   el.addEventListener('input',labels);
   el.addEventListener('change',labels);
   el.addEventListener('click',()=>{try{el.showPicker?.()}catch{ /* Native UI on iOS. */ }});
 }
 const dates=()=>{labels();arrive.min=today();leave.min=nextDay(arrive.value && arrive.value>=arrive.min ? arrive.value : arrive.min)};
 let way='tel', last=null;
 const drafts={tel:'',tg:''};
 function clearError(){
   error.textContent='';
   const bad=q('[aria-invalid]');
   if(bad){bad.removeAttribute('aria-invalid');bad.removeAttribute('aria-describedby')}
 }
 function invalid(el,text){
   clearError();el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',error.id);
   error.textContent=text;el.focus();
 }
 function mode(next){
   drafts[way]=contact.value;way=next;
   for(const b of dialog.querySelectorAll('[data-way]'))b.setAttribute('aria-pressed',String(b.dataset.way===way));
   contact.type=way==='tel'?'tel':'text';contact.inputMode=contact.type;
   contact.placeholder=way==='tel'?'+7 (___) ___-__-__':'@username';
   contact.setAttribute('aria-label',way==='tel'?'Номер телефона':'Имя пользователя в Telegram');
   contact.value=drafts[way];clearError();
 }
 function setGuests(n){guests.value=String(Math.max(1,n));q('[data-step="-1"]').disabled=n<=1}
 function screen(done){
   clearError();form.hidden=done;preview.hidden=!done;
   title.textContent=done?'Ваша заявка':initial;dialog.scrollTop=0;
 }
 // Only the opt-in preview counts time. No form values are persisted.
 const timed=new URLSearchParams(location.search).get('form')==='5min';
 const key='bp-short-form:seen:20261215';
 let seen=false, timer, start=null, remaining=5*60*1000;
 if(timed){try{seen=sessionStorage.getItem(key)==='1'}catch{}}
 function stopPrompt(){
   seen=true;clearTimeout(timer);
   document.removeEventListener('visibilitychange',schedule);
   if(timed){try{sessionStorage.setItem(key,'1')}catch{}}
 }
 function schedule(){
   clearTimeout(timer);
   if(seen)return;
   if(start!==null)remaining-=Math.max(0,performance.now()-start);
   start=null;
   if(document.hidden)return;
   if(remaining>0){
     start=performance.now();
     timer=setTimeout(schedule,Math.ceil(remaining));
     return;
   }
   const busy=document.querySelector('dialog[open],.t-popup_show,.bpc-calendar-open,.nolimShow1185050696,body.locked,.t-body_popup-showed,.t-body_scroll-locked,.t-zoomer__show');
   const focused=document.activeElement?.closest('input,textarea,select,form,[contenteditable="true"],#bb-stay');
   const booking=document.querySelector('#bb-stay')?.getBoundingClientRect();
   const selecting=booking && booking.height>0 && booking.top<innerHeight && booking.bottom>0;
   if(busy||focused||selecting||document.fullscreenElement){
     timer=setTimeout(schedule,5000);
     return;
   }
   open(document.activeElement);
 }
 function open(trigger){
   if(dialog.open)return;
   stopPrompt();
   last=trigger;dates();screen(false);dialog.showModal();
 }
 document.addEventListener('click',e=>{
   const trigger=e.target.closest('#aud-pick [data-bp-fast]');
   if(trigger){e.preventDefault();e.stopImmediatePropagation();open(trigger)}
 },true);
 window.addEventListener('keydown',e=>{
   if(dialog.open && e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();dialog.close()}
 },true);
 q('.sf-x').onclick=()=>dialog.close();
 dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
 dialog.addEventListener('close',()=>{
   form.reset();mode('tel');contact.value='';drafts.tel=drafts.tg='';q('#sf-summary').textContent='';setGuests(2);
   if(last&&last.isConnected)last.focus({preventScroll:true});
 });
 for(const b of dialog.querySelectorAll('[data-way]'))b.onclick=()=>mode(b.dataset.way);
 for(const b of dialog.querySelectorAll('[data-step]'))b.onclick=()=>setGuests(Number(guests.value)+Number(b.dataset.step));
 form.addEventListener('input',clearError);
 arrive.addEventListener('change',()=>{dates();if(leave.value&&leave.value<leave.min)leave.value='';labels()});
 q('#sf-edit').onclick=()=>{screen(false);q('.sf-x').focus()};
 form.addEventListener('submit',e=>{
   e.preventDefault();e.stopPropagation();dates();
   if(!arrive.value||!arrive.validity.valid)return invalid(arrive,'Выберите дату заезда, начиная с сегодняшнего дня.');
   if(!leave.value||!leave.validity.valid)return invalid(leave,'Выберите дату выезда позже заезда.');
   const v=contact.value.trim(), digits=v.replace(/\D/g,'');
   if(way==='tel'&&(!/^\+?[\d ()-]+$/.test(v)||!(/^[78]\d{10}$/.test(digits)||/^\d{10}$/.test(digits)||(/^\+[1-9]/.test(v)&&!v.startsWith('+7')&&digits.length>=8&&digits.length<=15))))return invalid(contact,'Проверьте номер телефона и код страны.');
   if(way==='tg'&&!/^@?[a-z][a-z0-9_]{3,30}[a-z0-9]$/i.test(v))return invalid(contact,'Укажите имя в Telegram, например @username.');
   if(!consent.checked)return invalid(consent,'Подтвердите согласие на обработку данных.');
   const fmt=s=>s.split('-').reverse().join('.');
   const recipient=way==='tel'?v:'@'+v.replace(/^@/,'');
   q('#sf-summary').textContent=fmt(arrive.value)+' — '+fmt(leave.value)+'\nГостей — '+guests.value+'\n'+(way==='tel'?'Телефон':'Telegram')+' — '+recipient;
   screen(true);q('#sf-edit').focus();
 });
 const direct=location.hash==='#short-form'||(location.protocol==='file:'&&!location.hash);
 if(timed&&!direct&&!seen){
   document.addEventListener('visibilitychange',schedule);
   schedule();
 }
 if(direct||location.hash==='#aud-pick'){
   const go=()=>{
    const trigger=document.querySelector('#aud-pick [data-bp-fast]');
    if(trigger)trigger.closest('.aud-pick__card').scrollIntoView({block:'center',behavior:'instant'});
    if(direct)open(trigger);
   };
   document.addEventListener('DOMContentLoaded',()=>setTimeout(go,50),{once:true});
 }
})();
</script>
