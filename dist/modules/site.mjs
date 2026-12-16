import {t,getLanguage,setLanguage,translatePage} from './i18n.mjs';
const page=document.body.dataset.page||'home';
const nav=[['home','Home','./index.html'],['tasks','Tasks','./tasks.html'],['demos','Demos','./demos.html'],['results','Results','./benchmark.html'],['about','About','./about.html']];
const taskPages=['native','instruments','sandbox','robots'];
const section=taskPages.includes(page)?'tasks':page;
const header=document.querySelector('[data-site-header]');
header.innerHTML=`<header class="site-header unified-header"><a class="wordmark" href="./index.html"><img src="./mark.svg" alt="" width="30" height="30">Skydive<span>Lab</span></a><button class="nav-menu quiet" type="button" aria-expanded="false" aria-controls="site-navigation">Menu</button><nav id="site-navigation" aria-label="Main navigation">${nav.map(([id,label,url])=>`<a href="${url}"${id===section?' aria-current="page"':''}>${label}</a>`).join('')}</nav><button id="site-language" class="quiet language-switch" type="button" data-no-translate></button></header>`;
const menu=header.querySelector('.nav-menu');
menu.onclick=()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));header.querySelector('nav').classList.toggle('is-open',open);};
document.addEventListener('keydown',e=>{if(e.key==='Escape'){menu.setAttribute('aria-expanded','false');header.querySelector('nav').classList.remove('is-open');}});
const button=document.getElementById('site-language');
button.onclick=()=>setLanguage(getLanguage()==='en'?'zh':'en');
const names={robots:'Robot task ports',native:'Robot laboratory',instruments:'Scientific instruments',sandbox:'Browser experiments'};
const crumb=document.querySelector('[data-breadcrumb]');
if(crumb)crumb.innerHTML=`<a href="./index.html">Home</a><span>/</span>${taskPages.includes(page)?'<a href="./tasks.html">Tasks</a><span>/</span>':''}<span>${names[page]||nav.find(x=>x[0]===page)?.[1]||''}</span>`;
const footer=document.querySelector('[data-site-footer]');
if(footer)footer.innerHTML='<footer class="unified-footer"><a class="wordmark" href="./index.html">Skydive<span>Lab</span></a><p>Science through the screen.</p><a href="./about.html#sources">Benchmarks and sources</a><a href="https://github.com/HaochengWang23/SkydiveLab">GitHub</a></footer>';
const title=document.title;
function update(){button.textContent=getLanguage()==='en'?'中文':'English';button.setAttribute('aria-label',getLanguage()==='en'?'切换为中文':'Switch to English');document.title=t(title);translatePage();}
window.addEventListener('languagechange',update);update();

if(page==='home'&&['#catalog','#experiments','#lab'].includes(location.hash))location.replace(location.hash==='#catalog'?'./tasks.html#catalog':'./sandbox.html'+location.search+location.hash);
