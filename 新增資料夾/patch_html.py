#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""讀取 index.html，注入回顧歷史下拉選單（未來需密碼）+ 12/31 跨年倒數視窗，產生 index_new.html。用法: python patch_html.py [輸入] [輸出]，可重複執行不疊加。"""
import sys, re
from pathlib import Path
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('index.html')
DST = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('index_new.html')
PATCH = r'''
<!-- ===== PATCH: HISTORY_NEWYEAR_V1 START ===== -->
<style>
#musicFloatBtn{opacity:1!important;pointer-events:auto!important;z-index:9999!important}
#newYearChip{display:none;margin:8px auto 2px;width:fit-content;max-width:96%;padding:9px 16px;border-radius:999px;color:#fff;font-weight:900;font-size:14px;text-align:center;background:linear-gradient(90deg,#111827,#7c2d12,#db2777,#f59e0b,#111827);background-size:300% 100%;animation:histFlow 3s linear infinite;box-shadow:0 0 28px rgba(245,158,11,.75)}
#newYearChip.show{display:block}
.cheer-message.newyear-special,.cheer-message.festival-special{font-size:1.08rem!important;line-height:1.75!important;color:#831843!important;-webkit-text-fill-color:#831843!important;text-shadow:none!important;background:linear-gradient(135deg,#fffbeb,#fdf2f8,#eef2ff);border:2px solid #fbbf24;border-radius:20px;padding:16px 14px;box-shadow:0 0 34px rgba(245,158,11,.55),inset 0 0 24px rgba(236,72,153,.18);animation:nyGlow 1.6s ease-in-out infinite alternate}
@keyframes nyGlow{from{transform:scale(1)}to{transform:scale(1.018);box-shadow:0 0 52px rgba(236,72,153,.75),inset 0 0 30px rgba(245,158,11,.3)}}
#nyOverlay{position:fixed;inset:0;z-index:10000;display:none;overflow:hidden;background:radial-gradient(circle at 50% 35%,#581c87 0,#1e1b4b 42%,#030712 100%);color:#fff;text-align:center}
#nyOverlay.show{display:block}
#nyCanvas{position:absolute;inset:0;width:100%;height:100%}
.ny-inner{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:20px}
.ny-title{font-size:clamp(22px,6vw,40px);font-weight:900;text-shadow:0 0 24px #f472b6;line-height:1.35}
#nyCount{font-size:clamp(110px,34vw,260px);font-weight:900;line-height:1;background:linear-gradient(180deg,#fff,#fde68a,#f59e0b,#ec4899);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 34px rgba(245,158,11,.9));animation:nyPop .92s ease-in-out infinite}
@keyframes nyPop{0%{transform:scale(.82) rotate(-2deg)}55%{transform:scale(1.12) rotate(2deg)}100%{transform:scale(1)}}
.ny-msg{font-size:clamp(17px,4.8vw,26px);font-weight:800;line-height:1.65;text-shadow:0 2px 18px #000;max-width:640px}
#nyClose{margin-top:22px;border:0;border-radius:999px;padding:13px 24px;font:900 16px 'Noto Sans TC',sans-serif;color:#831843;background:linear-gradient(90deg,#fde68a,#fbcfe8);cursor:pointer;box-shadow:0 0 30px rgba(251,191,36,.8)}
@keyframes histFlow{to{background-position:200% 50%}}
#historyTop{margin:0 0 6px;text-align:left;font-size:13px;color:#000;font-family:'Noto Sans TC',sans-serif}
#historyTop select{border:1px solid #999;background:#f3f4f6;color:#000;font-size:13px;font-family:inherit;padding:3px 6px;border-radius:6px;cursor:pointer}
#historyTop button{border:0;background:none;font-size:12px;color:#c2185b;cursor:pointer;font-family:inherit;padding:2px 4px;text-decoration:underline}
body.ny-shake{animation:nyShake .45s linear infinite}
@keyframes nyShake{0%,100%{transform:translate(0,0)}25%{transform:translate(2px,-2px)}50%{transform:translate(-2px,2px)}75%{transform:translate(2px,2px)}}

/* 字體放大（手機+電腦） */
.header .sub{font-size:.92rem!important}
.card .exam-name{font-size:1rem!important}
.card .countdown-label{font-size:.88rem!important}
.ref-list,.quiz-desc{font-size:.94rem!important;line-height:1.5!important}
.ref-title,.quiz-title{font-size:1.05rem!important}
.cheer-message{font-size:1.02rem!important;line-height:1.55!important}
.pooh-text{font-size:1.02rem!important}
.footer-note{font-size:.78rem!important}
@media (min-width:768px){
 body{padding:8px!important}
 .container{padding:12px 32px 14px!important;gap:5px 35px!important}
 #historyTop{grid-column:1/-1;margin:0!important;font-size:15px}
 #historyTop select{font-size:15px}
 #newYearChip{grid-column:1/-1;margin:2px auto!important;padding:7px 14px}
 .header h1{font-size:1.8rem!important;margin-bottom:2px!important}
 .header .sub{font-size:1.05rem!important}
 .divider{margin:2px 0 4px!important}
 .countdown-grid{margin-bottom:2px!important}
 .card{padding:9px 12px!important}
 .card .exam-name{font-size:1.12rem!important;margin-bottom:2px!important}
 .card .exam-date{font-size:.88rem!important;margin-bottom:2px!important}
 .card .countdown-label{font-size:.95rem!important;margin-bottom:2px!important}
 .countdown-display .num{font-size:1.7rem!important}
 .countdown-display .num.days{font-size:2.15rem!important}
 .reference-section,.quiz-section{padding-top:7px!important}
 .ref-title,.quiz-title{font-size:1.12rem!important;margin-bottom:5px!important}
 .ref-list{font-size:.97rem!important;line-height:1.42!important}
 .ref-item{margin-bottom:4px!important}
 .quiz-desc{font-size:.97rem!important;margin-bottom:8px!important;line-height:1.42!important}
 .quiz-start-btn{padding:10px 16px!important;font-size:1.1rem!important}
 .cheatsheet-toggle{padding:8px!important;font-size:1rem!important}
 .cheer-section{margin-top:2px!important;padding-top:8px!important}
 .cheer-message{font-size:1.22rem!important;line-height:1.45!important}
 .cheer-message.newyear-special,.cheer-message.festival-special{padding:10px 12px!important;line-height:1.5!important}
 .pooh-container{margin-top:2px!important;padding-top:7px!important;gap:12px!important}
 .pooh-container img{max-width:100px!important}
 .pooh-text{font-size:1.18rem!important}
 .footer-note{margin-top:2px!important;padding-top:6px!important;font-size:.85rem!important}
}
</style>
<div id="nyOverlay"><canvas id="nyCanvas"></canvas><div class="ny-inner">
<div class="ny-title" id="nyTitle">🎆 Winny，牽好我的手</div><div id="nyCount">10</div>
<div class="ny-msg" id="nyMsg">一起走進明年。</div>
<button id="nyClose" type="button">先回到頁面 💕</button></div></div>
<script>
(function(){
"use strict";
const BASE=new Date(2026,9,5); BASE.setHours(0,0,0,0);
const DAY=86400000;
const SPECIAL={
 "2026-12-31":"🎆 今年最後一天。謝謝妳，Winny。今晚，牽著手一起走進明年。💕"
};
let viewDate=null, nyTimer=null, nyDemo=false, celebrated=false, nyPopupShown=false;
const $=id=>document.getElementById(id);
const pad=n=>String(n).padStart(2,"0");
const key=d=>d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate());
const strip=d=>{const x=new Date(d);x.setHours(0,0,0,0);return x};
const today=()=>strip(new Date());
function msgFor(d){
  d=strip(d); const k=key(d);
  if(SPECIAL[k]) return SPECIAL[k];
  const together=Math.floor((d-new Date(2025,0,4))/DAY);
  if(k==="2027-08-19")return "Winny，我愛你 ❤️ 從2025/01/04相識到今天，我們一起走了 "+together+" 天，每一天都更愛你。情人節快樂，我的寶貝。";
  if(d.getDate()===14){try{const v=VALENTINE_DATA[d.getMonth()];
    if(d.getMonth()===8)return "🎶 9/14 音樂 & 相片情人節快樂！"+v.msg+" 從2025/01/04相識到今天，我們一起走了 "+together+" 天，每一天都更愛你。";
    return v.emoji+" "+v.name+"快樂！"+v.msg+" 我們已經一起走了 "+together+" 天，每一天都更愛你。";}catch(e){}}
  try{const f=(typeof FESTIVALS!=="undefined")?FESTIVALS.find(x=>x.date===k):null; if(f&&f.cheer) return f.cheer;}catch(e){}
  const idx=Math.round((d-BASE)/DAY);
  try{if(typeof DAILY_MESSAGES!=="undefined"&&DAILY_MESSAGES.length){
    if(idx<0) return "💕 那時候我們還在準備開始，但我已經決定要一直陪著妳了。";
    return DAILY_MESSAGES[idx%DAILY_MESSAGES.length];
  }}catch(e){}
  return "💖 Winny 加油，我一直都在。";
}
function ensureTop(){
  if($("historyTop"))return;
  const c=$("mainContainer"); if(!c)return;
  const bar=document.createElement("div");bar.id="historyTop";
  bar.innerHTML='切換歷史紀錄：<select id="histDate"></select>';
  c.insertBefore(bar,c.firstChild);
  const inp=$("histDate");
  const END=new Date(BASE.getTime()+330*DAY);
  for(let d=END;d>=BASE;d=new Date(d.getTime()-DAY)){
    const o=document.createElement("option");o.value=key(d);o.textContent=key(d)+(key(d)===key(today())?"（今天）":"");inp.appendChild(o);
  }
  inp.value=key(today());
  inp.onchange=()=>{const v=inp.value;if(!v)return;if(v===key(today())){backToday();return;}
    const q=v.split("-").map(Number);const d=new Date(q[0],q[1]-1,q[2]);
    if(d>today()){
      const pw=prompt("🔒 未來的日子要輸入密碼才能看：");
      if(pw!=="1314520"&&pw!=="2027"){alert("🙈 密碼錯誤，不要偷看喔！");inp.value=key(viewDate||today());return;}
      if(pw==="2027"){showDate(d);if(d.getMonth()===11&&d.getDate()===31)setTimeout(()=>startNewYear(true),400);return;}
    }
    showDate(d);};
}
function ensureBadge(){
  ensureTop();
  if($("newYearChip"))return;
  const cheer=document.querySelector(".cheer-section");
  const chip=document.createElement("div");chip.id="newYearChip";
  if(cheer)cheer.parentNode.insertBefore(chip,cheer);
}
let rendering=false;
function renderCountdownAsOf(d){
  if(rendering)return; rendering=true;
  try{if(typeof targets==="undefined"){rendering=false;return;}
  const now=new Date(), sim=strip(d).getTime()+(now-strip(now));
  const isQ=key(d)==="2027-08-19", isV=d.getDate()===14;
  targets.forEach(t=>{
    const diff=t.date-sim, set=(id,v)=>{const e=$(id);if(e&&e.textContent!==String(v))e.textContent=v};
    const card=$(t.cardId);
    if(card){card.classList.toggle("qixi",isQ);card.classList.toggle("valentine",!isQ&&isV);}
    if(diff<=0){set(t.dId,0);set(t.hId,"00");set(t.mId,"00");set(t.sId,"00");
      set(t.labelId,t.name+" ✅ 已完成");
      if(card){card.classList.add("done");card.classList.remove("urgent");}return;}
    if(card)card.classList.remove("done");
    const totalSec=Math.floor(diff/1000), days=Math.ceil(totalSec/86400);
    set(t.dId,days);set(t.hId,pad(Math.floor(totalSec%86400/3600)));
    set(t.mId,pad(Math.floor(totalSec%3600/60)));set(t.sId,pad(totalSec%60));
    set(t.labelId,t.name+" 倒數 "+days+" 天");
    if(card)card.classList.toggle("urgent",days>=1&&days<=5);
  });}catch(e){} rendering=false;
}
function showDate(d){
  d=strip(d);
  viewDate=d; ensureBadge();
  const cheer=$("cheerMessage"), sub=$("subText");
  const roc=d.getFullYear()-1911;
  if(cheer){cheer.className="cheer-message"+(SPECIAL[key(d)]?" newyear-special festival-special":"");
    cheer.textContent=msgFor(d)+" （民國 "+roc+"/"+pad(d.getMonth()+1)+"/"+pad(d.getDate())+"）";}
  if(sub)sub.textContent="🕰️ 正在回顧 "+d.getFullYear()+"/"+pad(d.getMonth()+1)+"/"+pad(d.getDate())+" 的我們";
  const is14=d.getDate()===14, is914=d.getMonth()===8&&is14, isQixiD=key(d)==="2027-08-19";
  let poohTxt="Winny，我會一直陪著你 💕";
  try{
    if(isQixiD)poohTxt="Winny，我愛你 ❤️ 七夕快樂！";
    else if(is914)poohTxt="🎶 感謝winny為我彈奏這首鋼琴曲🎶";
    else if(d.getDate()===14){const v=VALENTINE_DATA[d.getMonth()];poohTxt=v.emoji+" "+v.name+"快樂，我最愛你！ "+v.emoji;}
    else if(typeof targets!=="undefined"){
      const up=targets.map(t=>Math.ceil((t.date-strip(d))/DAY)).filter(x=>x>0);
      if(!up.length)poohTxt="🎉 超級厲害！我永遠為你驕傲！ 🏆";
      else{const mn=Math.min.apply(null,up);if(mn<=5)poohTxt="Winny，剩下 "+mn+" 天，我陪你 💪";}
    }
  }catch(e){}
  try{if(typeof renderPoohText==="function")renderPoohText(poohTxt);else{const pooh=$("poohText");if(pooh)pooh.textContent=poohTxt;}}catch(e){}
  const dot=$("dividerDot"); if(dot)dot.textContent=isQixiD?"💞":(d.getDate()===14?"💘":"❤️");
  let fest=null; try{fest=(typeof FESTIVALS!=="undefined")?FESTIVALS.find(x=>x.date===key(d)):null;}catch(e){}
  const fb=$("festivalBanner");
  if(fb){ if(fest){fb.textContent=fest.emoji+" "+fest.name+" "+fest.emoji;fb.className="festival-banner show "+fest.type;} else{fb.className="festival-banner";fb.textContent="";} }
  // 節日禮物視窗（如聖誕節）：切換到那天也要跳，跟當天打開一樣
  const oldGift=$("specialGiftModal"); if(oldGift)oldGift.remove();
  if(fest&&fest.giftUrl){
    const m=document.createElement("div");m.id="specialGiftModal";
    m.style.cssText="position:fixed;inset:0;z-index:300;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center;padding:12px";
    m.innerHTML='<div style="background:#fff;border-radius:24px;padding:28px 22px;max-width:420px;width:100%;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)">'
      +'<div style="font-size:3rem;margin-bottom:8px">'+fest.emoji+'</div>'
      +'<h2 style="margin:0 0 12px;color:#be123c;font-size:clamp(22px,6vw,30px)">'+(fest.giftTitle||fest.name)+'</h2>'
      +'<p style="margin:0 0 16px;font-size:clamp(16px,4.5vw,19px);font-weight:600;line-height:1.6">'+(fest.giftMessage||fest.cheer||"")+'</p>'
      +'<a href="'+fest.giftUrl+'" target="_blank" rel="noopener" style="display:block;padding:14px;border-radius:16px;background:linear-gradient(90deg,#e11d48,#16a34a);color:#fff;text-decoration:none;font-size:clamp(18px,5vw,23px);font-weight:900">'+(fest.giftButton||"🎁 打開禮物")+'</a>'
      +'<button id="specialGiftClose" type="button" style="margin-top:12px;background:none;border:0;color:#888;font-size:15px;cursor:pointer">先看看今天的加油 💕</button></div>';
    document.body.appendChild(m);
    $("specialGiftClose").onclick=()=>m.remove();
  }
  document.body.classList.toggle("valentine-mode",is14&&!isQixiD);
  const mc=$("mainContainer"); if(mc)mc.classList.toggle("valentine-mode",is14&&!isQixiD);
  if(cheer){cheer.classList.toggle("qixi",isQixiD);cheer.classList.toggle("valentine",is14&&!isQixiD);}
  const vb=$("valentineBanner");
  if(vb){ if(is914){vb.textContent="🎶 音樂&相片情人節快樂!~專屬 Winny 的浪漫日 🎶";vb.classList.add("show");} else if(is14&&!isQixiD){let vn="情人節",ve="💝";try{vn=VALENTINE_DATA[d.getMonth()].name;ve=VALENTINE_DATA[d.getMonth()].emoji;}catch(e){}
    vb.textContent=ve+" 今天是 "+vn+" ・ 專屬 Winny 的浪漫日 "+ve;vb.classList.add("show");} else{vb.classList.remove("show");vb.textContent="";} }
  const ps=$("photoMusicSection"); if(ps)ps.classList.toggle("show",is914&&!isQixiD);
  const mb=$("musicFloatBtn"); if(mb)mb.classList.add("show");
  const inp=$("histDate"); if(inp)inp.value=key(d);
  renderCountdownAsOf(d);
  const is1231=(d.getMonth()===11&&d.getDate()===31);
  const chip=$("newYearChip");
  if(chip){
    if(is1231){
      const now=new Date();const simEnd=new Date(now.getFullYear(),now.getMonth(),now.getDate()+1,0,0,0).getTime();
      const r=Math.max(0,Math.floor((simEnd-Date.now())/1000));
      chip.textContent="🎆 跨年夜倒數 "+pad(Math.floor(r/3600))+":"+pad(Math.floor(r%3600/60))+":"+pad(r%60)+"，Winny 牽好我的手 💕（點我看煙火）";
      chip.classList.add("show");chip.style.cursor="pointer";
      chip.onclick=()=>{
        const pw=prompt("🔒 輸入密碼：");
        if(pw==="2027"){startNewYear(true);return;}
        showCountdownWindow(new Date(new Date().setHours(24,0,0,0)).getTime());
      };
    }else{chip.classList.remove("show");chip.onclick=null;}
  }
  try{
    document.querySelectorAll(".modal-overlay").forEach(e=>e.remove());
    if(typeof showModal==="function"){
      const pure=msgFor(d);
      if(is1231)showCountdownWindow(new Date(new Date().setHours(24,0,0,0)).getTime());
      else if(is914)showModal({musicPhoto:true,cheerText:"🎶 還記得這首鋼琴曲嗎?~My Dear~"});
      else if(key(d)==="2027-08-19")showModal({qixi:true,cheerText:pure});
      else if(is14){let vv={name:"情人節",emoji:"💝"};try{vv=VALENTINE_DATA[d.getMonth()];}catch(e){}
        showModal({valentine:{name:vv.name,emoji:vv.emoji},cheerText:pure});}
      else{
        const up=(typeof targets!=="undefined"?targets:[]).map(t=>({name:t.name,emoji:t.emoji,days:Math.ceil((t.date-d)/DAY)})).filter(e=>e.days>=0);
        if(!up.length)showModal({isAllDone:true,cheerText:pure});
        else{const n=up.reduce((a,b)=>a.days<b.days?a:b);showModal({examName:n.name,days:n.days,cheerText:pure,emoji:n.emoji});}
      }
    }
  }catch(e){}
  burst(26);
}
function backToday(){viewDate=null;location.hash="";location.reload();}
// ---- 跨年晶片 + 當日特別小語 ----
function applyNewYearToday(){
  if(viewDate){renderCountdownAsOf(viewDate);return;}
  ensureBadge();
  const now=new Date(), k=key(now), chip=$("newYearChip");
  const inSeason=(now.getMonth()===11&&now.getDate()===31);
  if(SPECIAL[k]){const c=$("cheerMessage");if(c){c.className="cheer-message newyear-special festival-special";c.textContent=SPECIAL[k];}}
  if(chip&&inSeason){
    chip.classList.add("show");
    const target=new Date(now.getFullYear()+(now.getMonth()===0?-1:0),11,31,23,59,59);
    const next=new Date(target.getTime()+1000);
    if(now<next){const s=Math.max(0,Math.floor((next-now)/1000));
      chip.textContent="🎆 距離跨年還有 "+Math.floor(s/3600)+" 小時 "+Math.floor(s%3600/60)+" 分 "+(s%60)+" 秒，Winny 牽好我的手 💕";}
    else chip.textContent="🎉 2027 到了！愛你愛妻，新年快樂 Winny ❤️";
  }
  // 只有 12/31：跳出倒數訊息視窗（大時間＋煙火），關掉後不再跳
  if(now.getMonth()===11&&now.getDate()===31&&!nyPopupShown&&!(now.getHours()===23&&now.getMinutes()>=59)){
    nyPopupShown=true; showCountdownWindow();
  }
  // 23:59:00 起自動全螢幕倒數
  if(now.getMonth()===11&&now.getDate()===31&&now.getHours()===23&&now.getMinutes()>=59&&!celebrated&&!nyTimer){
    startNewYear(false);
  }
  if(viewDate)renderCountdownAsOf(viewDate);
}
// ---- 煙火 ----
let parts=[],raf=null;

// ---- 煙火音效（WebAudio 合成爆炸聲）＋暫停背景音樂 ----
let fwCtx=null,fwLast=0,bgWasPlaying=false;
function pauseBgForFireworks(){const a=$("girlfriendPiano");if(a&&!a.paused){bgWasPlaying=true;a.pause();try{updateMusicUI(false);}catch(e){}}}
function resumeBgAfterFireworks(){const a=$("girlfriendPiano");if(a&&bgWasPlaying){bgWasPlaying=false;const pr=a.play();if(pr&&pr.then)pr.then(()=>{try{updateMusicUI(true);}catch(e){}}).catch(()=>{});}}
function fireworkSound(big){
  const now=performance.now();if(now-fwLast<350)return;fwLast=now;
  try{
    fwCtx=fwCtx||new (window.AudioContext||window.webkitAudioContext)();
    if(fwCtx.state==="suspended")fwCtx.resume();
    const t=fwCtx.currentTime,vol=big?0.55:0.32;
    // 爆炸轟聲：噪音＋低通掃頻
    const len=fwCtx.sampleRate*0.8,buf=fwCtx.createBuffer(1,len,fwCtx.sampleRate),d=buf.getChannelData(0);
    for(let i=0;i<len;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/len,2);
    const src=fwCtx.createBufferSource();src.buffer=buf;
    const flt=fwCtx.createBiquadFilter();flt.type="lowpass";
    flt.frequency.setValueAtTime(900,t);flt.frequency.exponentialRampToValueAtTime(70,t+0.7);
    const g=fwCtx.createGain();g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(0.001,t+0.8);
    src.connect(flt);flt.connect(g);g.connect(fwCtx.destination);src.start(t);
    // 低頻 thump
    const o=fwCtx.createOscillator(),og=fwCtx.createGain();o.type="sine";
    o.frequency.setValueAtTime(110,t);o.frequency.exponentialRampToValueAtTime(38,t+0.5);
    og.gain.setValueAtTime(vol*0.9,t);og.gain.exponentialRampToValueAtTime(0.001,t+0.55);
    o.connect(og);og.connect(fwCtx.destination);o.start(t);o.stop(t+0.6);
    // 劈啪聲
    for(let k=0;k<(big?10:5);k++){
      const ct=t+0.15+Math.random()*0.7,cl=fwCtx.sampleRate*0.03;
      const cb=fwCtx.createBuffer(1,cl,fwCtx.sampleRate),cd=cb.getChannelData(0);
      for(let i=0;i<cl;i++)cd[i]=(Math.random()*2-1)*(1-i/cl);
      const cs=fwCtx.createBufferSource();cs.buffer=cb;
      const cf=fwCtx.createBiquadFilter();cf.type="highpass";cf.frequency.value=2500;
      const cg=fwCtx.createGain();cg.gain.value=0.12;
      cs.connect(cf);cf.connect(cg);cg.connect(fwCtx.destination);cs.start(ct);
    }
  }catch(e){}
}
function burst(n){
  const cv=$("nyCanvas");if(!cv||!$("nyOverlay").classList.contains("show"))return;
  const x=Math.random()*cv.width,y=cv.height*(0.18+Math.random()*0.45);
  const colors=["#fbbf24","#ec4899","#a78bfa","#38bdf8","#34d399","#fff"];
  for(let i=0;i<(n||70);i++){const a=Math.random()*Math.PI*2,v=2+Math.random()*7;
    parts.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-2,life:70+Math.random()*50,c:colors[i%colors.length],heart:Math.random()<.22});}
  if(!raf)tick();
  fireworkSound((n||70)>=100);
}
function tick(){
  const cv=$("nyCanvas"),ctx=cv.getContext("2d");
  if(cv.width!==innerWidth||cv.height!==innerHeight){cv.width=innerWidth;cv.height=innerHeight;}
  ctx.fillStyle="rgba(3,7,18,.18)";ctx.fillRect(0,0,cv.width,cv.height);
  parts=parts.filter(p=>p.life>0);
  parts.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.07;p.life--;
    ctx.globalAlpha=Math.max(p.life/90,0);ctx.fillStyle=p.c;
    if(p.heart){ctx.font="20px serif";ctx.fillText("💖",p.x,p.y);}
    else{ctx.beginPath();ctx.arc(p.x,p.y,3,0,7);ctx.fill();}});
  ctx.globalAlpha=1;
  raf=parts.length?requestAnimationFrame(tick):null;
  if(!parts.length)ctx.clearRect(0,0,cv.width,cv.height);
}
function startNewYear(demo){
  nyDemo=!!demo;celebrated=true;pauseBgForFireworks();
  $("nyOverlay").style.display="";$("nyOverlay").classList.add("show");document.body.classList.add("ny-shake");
  const end=demo?Date.now()+10000:new Date(new Date().getFullYear()+1,0,1,0,0,0).getTime();
  let last=null;
  clearInterval(nyTimer);
  nyTimer=setInterval(()=>{
    const remain=Math.ceil((end-Date.now())/1000);
    if(remain>0){
      if(remain!==last){last=remain;$("nyCount").textContent=remain;
        $("nyTitle").textContent=remain<=3?"💓 牽緊我":"🎆 Winny，牽好我的手";
        burst(remain<=5?110:55);
        try{navigator.vibrate&&navigator.vibrate(remain<=3?[120,60,120]:40);}catch(e){}
      }
    }else{
      clearInterval(nyTimer);nyTimer=null;document.body.classList.remove("ny-shake");
      $("nyCount").textContent="2027";$("nyCount").style.fontSize="clamp(70px,22vw,170px)";
      $("nyTitle").textContent="🎉 新年快樂，Winny！🎉";
      $("nyMsg").innerHTML="愛你愛妻的 2027，開始了。❤️<br>今年，也陪妳走到最後。";
      let i=0;const iv=setInterval(()=>{burst(130);if(++i>14){clearInterval(iv);setTimeout(resumeBgAfterFireworks,900);}},420);
      try{navigator.vibrate&&navigator.vibrate([200,100,200,100,400]);}catch(e){}
    }
  },120);
}
function showCountdownWindow(endOverride){
  pauseBgForFireworks();
  $("nyOverlay").style.display="";$("nyOverlay").classList.add("show");
  $("nyTitle").textContent="🎆 Winny，今晚一起跨年";
  $("nyMsg").textContent="牽著手，走進明年。";
  const end=endOverride||new Date(new Date().getFullYear()+1,0,1,0,0,0).getTime();
  clearInterval(nyTimer); let tickN=0;
  const upd=()=>{const r=Math.max(0,Math.floor((end-Date.now())/1000));
    if(r<=60){clearInterval(nyTimer);nyTimer=null;$("nyCount").style.fontSize="";startNewYear(false);return;}
    $("nyCount").style.fontSize="clamp(52px,16vw,110px)";
    $("nyCount").textContent=pad(Math.floor(r/3600))+":"+pad(Math.floor(r%3600/60))+":"+pad(r%60);
    if(tickN++%4===0)burst(45);};
  upd(); nyTimer=setInterval(upd,1000);
}
function startNewYearDemo(){startNewYear(true);}
$("nyClose").onclick=()=>{
  $("nyOverlay").classList.remove("show");$("nyOverlay").style.display="none";
  document.body.classList.remove("ny-shake");
  clearInterval(nyTimer);nyTimer=null;celebrated=false;parts=[];
  if(raf){cancelAnimationFrame(raf);raf=null;}
  $("nyCount").style.fontSize="";
  const inp=$("histDate");if(inp){inp.disabled=false;inp.style.pointerEvents="auto";}
  resumeBgAfterFireworks();
};
ensureBadge();applyNewYearToday();
try{
  const obs=new MutationObserver(()=>{if(viewDate&&!rendering)renderCountdownAsOf(viewDate);});
  ["d1","h1","m1","s1","label1","d2","h2","m2","s2","label2"].forEach(id=>{
    const e=$(id); if(e)obs.observe(e,{childList:true,characterData:true,subtree:true});
  });
}catch(e){}
setInterval(applyNewYearToday,1000);


// ---- 一頁顯示：緊湊行距＋依螢幕高度自動縮放（電腦/iPhone/Samsung/LINE 瀏覽器）----
try{
  const st=document.createElement("style");st.textContent=`
  html,body{line-height:1.25!important}
  body{padding:4px!important;align-items:flex-start!important}
  .container{padding:10px 16px 8px!important;gap:4px!important;margin:0 auto!important}
  .header{margin:0!important}.header h1{line-height:1.2!important;margin:0!important}
  .header .sub{line-height:1.25!important;margin:0!important}
  .divider{margin:2px 0!important}
  .countdown-grid{gap:8px!important;margin:0!important}
  .card{padding:8px 6px!important}
  .card .exam-name,.card .exam-date,.card .countdown-label{line-height:1.25!important;margin-bottom:1px!important}
  .reference-section,.quiz-section,.cheer-section,.pooh-container{margin-top:4px!important;padding-top:5px!important}
  .ref-title,.quiz-title{line-height:1.25!important;margin-bottom:2px!important}
  .ref-item{line-height:1.3!important;margin:1px 0!important}
  .quiz-desc{line-height:1.3!important;margin:1px 0 5px!important}
  .quiz-start-btn{padding:10px!important;line-height:1.2!important}
  .cheatsheet{margin-top:5px!important}.cheatsheet-toggle{padding:7px!important;line-height:1.2!important}
  .cheer-message{line-height:1.35!important}
  .pooh-container img{height:min(11vh,96px)!important;width:auto!important;object-fit:contain}
  .pooh-text{line-height:1.3!important;margin-top:1px!important}
  .footer-note{margin-top:2px!important;line-height:1.25!important}
  #historyTop{margin:0 0 4px!important;line-height:1.3!important}
  @media (max-width:767px){
    .container{padding:8px 12px 6px!important;border-radius:18px!important}
    .header h1{font-size:1.3rem!important}.header .sub{font-size:.92rem!important}
    .ref-item{font-size:.95rem!important}.quiz-desc{font-size:.95rem!important}
    .cheer-message{font-size:1rem!important}
  }`;
  document.head.appendChild(st);
  let fitTimer=null;
  function fitScreen(){
    const c=$("mainContainer");if(!c)return;
    const cheat=$("cheatsheetBody");
    if(cheat&&cheat.offsetHeight>20){c.style.zoom="1";return;} // 口訣展開時恢復原大小可捲動閱讀
    c.style.zoom="1";
    const h=c.offsetHeight+8,avail=window.innerHeight-4;
    let z=Math.min(1,avail/h); if(z<0.6)z=0.6;
    c.style.zoom=z.toFixed(3);
  }
  const queueFit=()=>{clearTimeout(fitTimer);fitTimer=setTimeout(fitScreen,60);};
  window.addEventListener("resize",queueFit);
  window.addEventListener("orientationchange",()=>setTimeout(fitScreen,300));
  window.addEventListener("load",queueFit);
  document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest("#cheatsheetToggle,#nyClose"))setTimeout(fitScreen,350);});
  [100,500,1200].forEach(t=>setTimeout(fitScreen,t));
  document.querySelectorAll("#poohContainer img").forEach(im=>im.addEventListener("load",queueFit));
}catch(e){}

// ---- 背景音樂：預設不播，點右下角 🎹 才播放 ----
try{
  const bgAudio=$("girlfriendPiano"), bgBtn=$("musicFloatBtn");
  if(bgAudio){
    if(!bgAudio.querySelector("source"))bgAudio.src="https://raw.githubusercontent.com/dustinchen26/test/refs/heads/master/output.mp3";
    bgAudio.loop=true; bgAudio.volume=0.55; bgAudio.pause();
    if(bgBtn){bgBtn.classList.add("show");bgBtn.title="點我播放 Winny 的鋼琴曲";}
    try{updateMusicUI(false);}catch(e){}
  }
}catch(e){}
})();
</script>
<!-- ===== PATCH: HISTORY_NEWYEAR_V1 END ===== -->
'''
def main():
    html = SRC.read_text(encoding='utf-8')
    html = re.sub(r'<!-- ===== PATCH: HISTORY_NEWYEAR_V1 START ===== -->.*?<!-- ===== PATCH: HISTORY_NEWYEAR_V1 END ===== -->', '', html, flags=re.S)
    # 背景音樂常駐：拿掉原本非 9/14 就藏按鈕、暫停音樂的邏輯
    html = html.replace("musicBtn.classList.remove('show');", "musicBtn.classList.add('show');")
    html = html.replace("if (!audio.paused) { audio.pause(); }", "")
    html = html.replace("updateMusicUI(false);\n            }\n\n            if (qixi)", "}\n\n            if (qixi)")
    assert 'id="cheerMessage"' in html and '</body>' in html
    DST.write_text(html.replace('</body>', PATCH + '\n</body>', 1), encoding='utf-8')
    print(f'完成：{SRC} -> {DST}')
if __name__ == '__main__':
    main()
