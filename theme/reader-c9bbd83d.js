
(() => {
 'use strict';
 const main=document.querySelector('main');
 if(!main || /print\.html$/.test(location.pathname)) return;
 const chapterMatch=location.pathname.match(/\/(0[123]-[^/]+)\/(\d+)-/);
 const isHome=!chapterMatch && !/\/appendix\//.test(location.pathname) && /\/(index\.html)?$/.test(location.pathname);
 const groupNames=['系统设计基础与可靠性机制','电商系统设计实战','跨领域系统设计'];
 function sidebar() {
  const box=document.querySelector('.sidebar-scrollbox');
  if(!box || !box.querySelector('.chapter')) return;
  if(!box.querySelector('.sidebar-brand')) {
   const brand=document.createElement('a');brand.className='sidebar-brand';
   const home=box.querySelector('a[href]');brand.href=home ? home.href : './';
   brand.innerHTML='可靠系统设计<small>RELIABLE SYSTEM DESIGN</small>';box.prepend(brand);
  }
  box.querySelectorAll('.chapter a').forEach(a=>{
   if(a.dataset.shortened) return;
   a.dataset.shortened='true'; a.title=a.textContent.trim();
   a.textContent=a.textContent.replace(/^第\s*(\d+)\s*章\s*/,(_,n)=>n.padStart(2,'0')+'  ').split('：')[0];
   if(a.textContent==='前言与阅读路线') a.textContent='首页与阅读路线';
  });
  box.querySelectorAll('.part-title').forEach((part,index)=>{
   if(part.querySelector('button')) return;
   const title=part.textContent; const button=document.createElement('button');
   button.className='part-toggle';button.type='button';button.textContent=title;
   const items=[];let next=part.nextElementSibling;
   while(next && !next.classList.contains('part-title')) {items.push(next);next=next.nextElementSibling;}
   part.textContent='';part.append(button);
   const key='rsd-part-'+index;
   let collapsed=false;try{collapsed=sessionStorage.getItem(key)==='closed';}catch{}
   if(items.some(item=>item.querySelector('a.active'))) collapsed=false;
   function render(){button.setAttribute('aria-expanded',String(!collapsed));items.forEach(item=>item.hidden=collapsed);}
   render();button.addEventListener('click',()=>{collapsed=!collapsed;render();try{sessionStorage.setItem(key,collapsed?'closed':'open');}catch{}});
  });
 }
 sidebar();
 const box=document.querySelector('.sidebar-scrollbox');
 if(box){const observer=new MutationObserver(sidebar);observer.observe(box,{childList:true,subtree:true});}
 main.querySelectorAll('table').forEach(table=>{const wrap=document.createElement('div');wrap.className='table-scroll';wrap.tabIndex=0;wrap.setAttribute('role','region');wrap.setAttribute('aria-label','可横向滚动的表格');table.before(wrap);wrap.append(table);});
 if(isHome) {
  document.body.classList.add('home-page');
  const links=[...main.querySelectorAll('a[href]')];
  const find=n=>links.find(a=>new RegExp('/?'+String(n).padStart(2,'0')+'-[^/]+\\.html').test(a.getAttribute('href')))?.getAttribute('href');
  const landing=document.createElement('section');landing.className='home-landing';
  landing.innerHTML='<div class="home-hero"><div class="home-kicker">RELIABLE SYSTEM DESIGN</div><h2>可靠系统设计</h2><p class="home-subtitle">从业务建模、架构决策到生产实践</p><p class="home-description">理解系统需要保证什么，谁拥有最终事实，以及失败之后如何恢复。通过三篇业务与工程实践，建立可解释、可验证的设计方法。</p><div class="home-actions"><a class="home-button" href="'+find(1)+'">从第一章开始 →</a><a class="home-button secondary" href="#learning-paths">选择阅读路线</a></div><div class="home-meta">3 篇 · 19 章 · 面向后端工程师与技术负责人</div></div><div class="home-section-title">循序阅读 <small>从通用机制走向复杂业务</small></div>';
  const cards=document.createElement('div');cards.className='home-parts';
  const descriptions=['从模型、代码和生产治理开始，理解异步交付、业务流程、任务执行与权限隔离。','沿搜索、商品详情、结算与计价进入库存和订单，再以秒杀检验高并发下的设计。','对照短链接、准实时统计、Feed 与即时通讯，检验不同业务里的承诺与取舍。'];
  [1,9,16].forEach((n,i)=>{
   const card=document.createElement('a');card.className='home-part';card.href=find(n);
   card.innerHTML='<span>PART 0'+(i+1)+' · '+['01—08','09—15','16—19'][i]+' 章</span><strong>'+groupNames[i]+'</strong><p>'+descriptions[i]+'</p><em>进入第 '+n+' 章 →</em>';
   cards.append(card);
  });landing.append(cards);
  const routes=document.createElement('section');routes.id='learning-paths';
  routes.innerHTML='<div class="home-section-title">带着问题阅读 <small>按当前任务选择起点</small></div><div class="home-routes">'+[[1,'评审一个技术方案','需求与约束 → 数据建模 → 编码评审 → 生产治理'],[13,'处理下单超时','库存预占 → 订单状态 → 查单、重试与补偿'],[6,'恢复中断的工作','业务生命周期 → 任务接管 → 消息与权限边界']].map(([n,t,d])=>'<div class="home-route"><a href="'+find(n)+'">'+t+' ↗</a><span>'+d+'</span></div>').join('')+'</div>';
  landing.append(routes);
  const original=document.createElement('details');original.className='home-original';original.id='full-guide';
  const label=document.createElement('summary');label.textContent='前言、阅读准备与完整章节目录';original.append(label);
  [...main.children].forEach(el=>original.append(el));main.append(landing,original);
  if(location.hash && location.hash!=='#learning-paths') original.open=true;
  window.addEventListener('hashchange',()=>{if(location.hash!=='#learning-paths')original.open=true;});
 } else if(chapterMatch) {
  const context=document.createElement('div');context.className='chapter-context';
  context.textContent=groupNames[Number(chapterMatch[1].slice(0,2))-1]+' / 第 '+Number(chapterMatch[2])+' 章';main.prepend(context);
  const headings=[...main.querySelectorAll('h2[id],h3[id]')];
  if(headings.length) {
   const toc=document.createElement('details');toc.className='page-toc';toc.open=matchMedia('(min-width:1500px)').matches;
   const label=document.createElement('summary');label.textContent='本章导航';toc.append(label);
   const list=document.createElement('ol');
   headings.forEach(h=>{const li=document.createElement('li');if(h.tagName==='H3')li.className='toc-sub';const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;li.append(a);list.append(li);});
   toc.append(list);const first=main.querySelector('h2');first.before(toc);
   const observer=new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting){list.querySelectorAll('a').forEach(a=>a.setAttribute('aria-current',String(decodeURIComponent(a.hash)==='#'+e.target.id)));}});},{rootMargin:'-10% 0px -70% 0px'});
   headings.forEach(h=>observer.observe(h));
  }
  const progress=document.createElement('div');progress.className='reading-progress';progress.setAttribute('aria-hidden','true');document.body.append(progress);
  let scheduled=false;
  const update=()=>{const max=document.documentElement.scrollHeight-innerHeight;progress.style.width=(max>0?Math.min(100,Math.max(0,scrollY/max*100)):100)+'%';scheduled=false;};
  addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(update);}},{passive:true});addEventListener('resize',update);update();
 }
})();
