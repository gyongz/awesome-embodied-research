'use strict';
const $ = id => document.getElementById(id);
const tabs = Array.from(document.querySelectorAll('nav button'));
const controls = ['q','track','team','period','resource','order','from','to','day'];
const params = new URLSearchParams(location.search);
const storage = 'embodied-research-favorites-v1';
const size = 20;
let tab = tabs.some(b=>b.value===params.get('tab')) ? params.get('tab') : 'all';
let reference=null, page = 1, saved = new Set(), data, papers, news;
try { saved = new Set(JSON.parse(localStorage.getItem(storage) || '[]')); } catch {}
function node(tag, cls, value) {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (value != null) el.textContent = value;
  return el;
}
function icon(path) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg','svg');
  const p = document.createElementNS(svg.namespaceURI,'path');
  svg.setAttribute('viewBox','0 0 24 24');
  svg.setAttribute('aria-hidden','true');
  p.setAttribute('d',path);
  svg.append(p);
  return svg;
}
function link(text, href) {
  if (!/^https?:\/\//i.test(href)) return node('span','',text);
  const a = node('a','',text);
  a.href = href;
  a.target = '_blank';
  a.rel = 'noopener noreferrer';
  return a;
}
function normal(s) { return s.normalize('NFKC').toLowerCase().replace(/[\s_‐‑–—-]+/g, ''); }
function prepare(r) {
  const teams = r.team ? [r.team] : Object.keys(r.teams);
  const names = teams.map(t=>t+' '+(data.aliases[t]||''));
  const resources = new Map();
  const links = r.team ? {[r.kind]: r.url, ...r.links} : r.links;
  for (const [label,href] of Object.entries(links)) {
    let k = /代码|GitHub/.test(label) || /^https?:\/\/github\.com\//i.test(href) ? '代码' :
            /数据/.test(label) ? '数据' : /模型|权重/.test(label) ? '模型' : '项目';
    if (r.team && k==='项目' && label===r.kind) continue;
    resources.set(k, href);
    if (label.includes('权重')) resources.set('模型',href);
  }
  const text = [r.title,r.id,r.kind,r.note,r.url,...names,...(r.authors||[]),...(r.tracks||[]),
                ...(r.reading?.zh||[]),...(r.reading?.original||[])].join(' ');
  return {r,teams,resources,text:normal(text),key:r.id||r.url};
}
function bookmark(item) {
  const button=node('button','bookmark');
  button.append(icon('M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17l-7-4z'));
  function state() {
    const active=saved.has(item.key);
    button.setAttribute('aria-pressed',active);
    button.title=active?'取消收藏':'收藏';
    button.setAttribute('aria-label',button.title+' '+item.r.title);
  }
  state();
  button.onclick=()=>{
    if (saved.has(item.key)) saved.delete(item.key); else saved.add(item.key);
    try { localStorage.setItem(storage, JSON.stringify([...saved])); }
    catch { $('warning').hidden=false; $('warning').textContent='浏览器未允许存储，收藏仅在本页有效。'; }
    state();
    if (tab==='saved') render();
  };
  return button;
}
function article(item) {
  const {r,teams,resources}=item;
  const el=node('article'), meta=node('div','meta'), title=node('div','title');
  meta.append(node('time','',r.date));
  for(const name of teams) meta.append('·',link(name, r.team?r.url:r.teams[name]));
  if(r.kind && r.tracks) meta.append(node('span','tag',r.kind));
  for(const label of (r.tracks||[r.kind])) meta.append(node('span','tag',label));
  const h=node('h2'), actions=node('div','actions');
  h.append(link(r.title,r.url));
  const source=link((r.team?'来源':'论文')+' ↗',r.url);
  source.prepend(icon('M14 3h7v7m0-7L10 14M10 5H4v15h15v-6'));
  actions.append(source);
  const extra=[...resources].find(([,href])=>href!==r.url);
  if(extra) {
    const a=link(extra[0]+' ↗',extra[1]);
    a.prepend(icon('m7 6-5 6 5 6m10-12 5 6-5 6M14 3l-4 18'));
    actions.append(a);
  }
  actions.append(bookmark(item));
  title.append(h,actions);
  el.append(meta,title);
  if (r.team) {
    if(r.note) el.append(node('p','summary',r.note));
    for (const [k,v] of Object.entries(r.links||{})) if(v!==extra?.[1]) el.append(link(k+' ↗ ',v));
    return el;
  }
  const reading=r.reading||{}, zh=reading.zh||[];
  el.append(node('p','summary',zh[0]||'中文摘译待补充，可展开查看英文原句或原文。'));
  const details=node('div','details'), more=node('button','more');
  details.hidden=true;
  if(zh[1]) {
    details.append(node('strong','','方法与创新线索'),node('p','',zh[1]));
  }
  if(reading.original?.length) {
    details.append(node('small','', (reading.edited?'中文校订':'机器摘译，术语及数值请核对原文')+
      ' · 摘要原句'+(reading.version?' · arXiv v'+reading.version:'')));
    for(const s of reading.original) details.append(node('p','',s));
  }
  if(r.mentions?.length){
    const refs=node('p','refs','提及项目　');
    for(const name of r.mentions){
      const kind=Object.keys(data.resources).find(k=>data.resources[k].some(item=>item.name===name));
      if(kind) refs.append(internal(name+'　',{tab:kind,q:name}));
    }
    details.append(refs);
  }
  if(r.authors?.length) details.append(node('small','','作者　'+r.authors.join('、')));
  details.append(node('small','',[r.id,r.first_seen && r.first_seen+' 首次收录'].filter(Boolean).join(' · ')));
  for (const [k,v] of Object.entries(r.links)) details.append(link(k+' ↗　',v));
  function label() {
    more.replaceChildren(details.hidden?'展开解读':'收起解读',icon('m5 8 7 7 7-7'));
    more.setAttribute('aria-expanded',!details.hidden);
  }
  label();
  more.onclick=()=>{details.hidden=!details.hidden;label();};
  el.append(details,more);
  return el;
}
function dayOffset(days) {
  const d=new Date(data.as_of+'T00:00:00Z');
  d.setUTCDate(d.getUTCDate()-days);
  return d.toISOString().slice(0,10);
}
function render() {
  const daily=tab==='daily', newsOnly=tab==='news';
  tabs.forEach(btn=>btn.setAttribute('aria-pressed',btn.value===tab));
  $('day').hidden=!daily;
  $('track').hidden=newsOnly;
  $('range').hidden=$('period').value!=='custom';
  const v=Object.fromEntries(controls.map(id=>[id,$(id).value]));
  const query=new URLSearchParams();
  if(tab!=='all') query.set('tab',tab);
  if(reference) query.set('ref',reference.name);
  for(const id of controls) if(v[id] && (daily||id!=='day') && (!$('range').hidden||!['from','to'].includes(id))) query.set(id,v[id]);
  history.replaceState(null,'',location.pathname+(query.size?'?'+query:''));
  $('clear').hidden=!(reference||v.q||v.team||v.track||v.period||v.resource||v.order);
  const keywords=v.q.trim().split(/\s+/).map(normal);
  const from=v.period==='custom'?v.from:v.period?dayOffset(Number(v.period)-1):'';
  const to=v.period==='custom'?v.to:data.as_of;
  let rows=tab==='all'?papers:newsOnly?news:[...papers,...news];
  rows=rows.filter(({r,teams,resources,key,text})=>
    (!reference || reference.papers.includes(r.id)) &&
    (!daily || r.first_seen===v.day) && (tab!=='saved'||saved.has(key)) &&
    (!v.team || (v.team==='*'?teams.length:teams.includes(v.team))) &&
    (!v.track || r.tracks?.includes(v.track) || r.kind===v.track) && (!v.resource || resources.has(v.resource)) &&
    (!from||r.date>=from) && (!to||r.date<=to) && keywords.every(k=>text.includes(k)));
  rows.sort((a,b)=>(v.order==='industry'?(+!!b.teams.length)-(+!!a.teams.length):0) ||
    (v.order==='early'?1:-1)*a.r.date.localeCompare(b.r.date));
  const length=rows.length, n=rows.filter(x=>x.r.team).length;
  const context=reference?'标题或摘要提及 '+reference.name+' 的论文，提及不代表参加过该项评测。':daily?'首次收录 '+(length-n)+' 篇论文、'+n+' 条动态，含补采。下方显示原始日期。':
    newsOnly?'仓库日期为平台创建时间，正式发布以团队公告为准。':
    tab==='saved'?'收藏保存在当前浏览器中。':'';
  $('context').hidden=!context;
  $('context').textContent=context;
  $('count').textContent='共 '+length.toLocaleString('en-US')+' 条结果';
  const last=Math.max(1,Math.ceil(length/size));
  page=Math.min(page,last);
  const list=rows.slice((page-1)*size,page*size).map(article);
  $('results').replaceChildren(...list);
  if(!length) $('results').append(node('p','empty',tab==='saved'&&!saved.size?'还没有收藏，点击条目右侧的书签即可保存。':'没有匹配结果，请调整条件或选择其他日期。'));
  $('paging').replaceChildren();
  if(last>1) {
    function turn(text,delta,disabled) {
      const btn=node('button','',text);
      btn.disabled=disabled;
      btn.onclick=()=>{page+=delta;render();document.querySelector('nav').scrollIntoView();};
      return btn;
    }
    $('paging').append(turn('上一页',-1,page===1),page+' / '+last,turn('下一页',1,page===last));
  }
}
function init(json) {
  data=json;
  papers=data.papers.map(prepare);
  news=data.news.map(prepare);
  $('stats').textContent='收录 '+papers.length.toLocaleString('en-US')+' 篇论文 · '+papers.filter(p=>p.teams.length).length+' 篇机构论文 · '+news.length+' 条官方动态';
  $('date').textContent='更新于 '+data.as_of+' · 北京时间';
  const section=params.get('tab');
  const explore=['datasets','benchmarks','boards'].includes(section);
  document.querySelector('[data-section="'+(explore?section:'all')+'"]').setAttribute('aria-current','page');
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!e.target.matches('input,select')){e.preventDefault();$('q').focus();}
  });
  if(explore){initExplorer(section);return;}
  if(tab==='all') reference=Object.values(data.resources).flat().find(r=>r.name===params.get('ref'));
  if(data.issues.length) {
    $('warning').hidden=false;
    $('warning').textContent='本次未完成采集或核验的来源有 '+data.issues.join('、')+'，已保留历史数据。';
  }
  for (const t of new Set(papers.flatMap(p=>p.r.tracks))) $('track').add(new Option(t,t));
  const types=node('optgroup');
  types.label='论文类型';
  for (const k of new Set(papers.map(p=>p.r.kind).filter(Boolean))) types.append(new Option(k,k));
  $('track').append(types);
  for (const t of [...new Set([...papers,...news].flatMap(p=>p.teams))].sort())
    $('team').add(new Option(data.aliases[t]?data.aliases[t]+' · '+t:t,t));
  const days=[...new Set([data.as_of,...[...papers,...news].map(p=>p.r.first_seen).filter(Boolean)])].sort().reverse();
  for(const d of days) $('day').add(new Option(d,d));
  for(const id of controls) {
    if(params.has(id)) $(id).value=params.get(id);
    if($(id).selectedIndex===-1) $(id).selectedIndex=0;
    $(id).addEventListener(id==='q'?'input':'change',()=>{page=1;render();});
  }
  if(tab==='news') $('track').value='';
  for(const btn of tabs) btn.onclick=()=>{
    reference=null;tab=btn.value;
    if(tab==='news') $('track').value='';
    page=1;render();
  };
  $('clear').onclick=()=>{reference=null;for(const id of controls) if(id!=='day') $(id).value='';page=1;render();};
  render();
}
fetch('index.json').then(r=>{if(!r.ok) throw new Error(r.status);return r.json();}).then(init).catch(e=>{
  $('stats').textContent='目录载入失败，请刷新重试或通过 GitHub 阅读。';
  console.error(e);
});
