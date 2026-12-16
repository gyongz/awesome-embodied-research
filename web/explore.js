'use strict';
function internal(label, options) {
  const a=node('a','',label);
  a.href='?'+new URLSearchParams(options);
  return a;
}
function optionList(id, pairs, selected) {
  const select=$(id);
  select.replaceChildren(...pairs.map(([label,value])=>new Option(label,value)));
  if(pairs.some(([,value])=>value===selected)) select.value=selected;
}
function directoryRow(r) {
  const row=node('article','resource-row');
  const meta=node('div','meta');
  meta.append(node('span','domain',r.domain), '·', r.environment);
  for(const text of r.features) meta.append(node('span','tag',text));
  const title=node('h2');
  title.append(link(r.name,r.url));
  const links=node('div','resource-links');
  links.append(link('项目主页 ↗',r.url));
  if(r.access) links.append(link(r.access.includes('huggingface.co')?'获取数据 ↗':'使用说明 ↗',r.access));
  if(r.papers.length) links.append(internal(r.papers.length+' 篇相关论文 →',{ref:r.name}));
  if(r.boards?.length) links.append(internal('查看排行榜 →',{tab:'boards',board:r.boards[0]}));
  row.append(meta,title,node('p','summary',r.description),links);
  return row;
}
function leaderboard(b, metric, keywords) {
  const values=b.rows.slice().sort((a,c)=>c.values[metric]-a.values[metric]);
  const table=node('table','scores');
  const head=table.createTHead().insertRow();
  const unit=b.metrics[metric].endsWith('%')?'%':'';
  for(const label of ['排名','方法与提交方',b.metrics[metric]+' ↓','分项成绩']){
    const th=node('th','',label);
    th.scope='col';
    head.append(th);
  }
  const body=table.createTBody();
  let rank=0;
  values.forEach((row,index)=>{
    const score=row.values[metric];
    if(!index||score!==values[index-1].values[metric]) rank=index+1;
    if(!keywords.every(k=>normal([row.name,row.team,row.tag].join(' ')).includes(k))) return;
    const tr=body.insertRow();
    const number=node('span',rank<=3?'place winner':'place',rank);
    tr.insertCell().append(number);
    const identity=tr.insertCell();
    identity.append(row.url?link(row.name+' ↗',row.url):node('strong','',row.name));
    identity.append(node('small','',row.team));
    if(row.tag) identity.append(node('small','mark',row.tag));
    if(row.note) {
      const info=node('details');
      info.append(node('summary','','评测备注'),node('p','',row.note));
      identity.append(info);
    }
    const value=tr.insertCell(),bar=node('div','gauge'), fill=node('div');
    fill.style.width=score+'%';
    bar.append(fill);
    value.append(node('strong','',score.toFixed(2)+unit),bar);
    const parts=tr.insertCell();
    b.metrics.forEach((label,i)=>{
      if(i===metric) return;
      const sub=node('span','subscore');
      sub.append(label.replace(' %','')+' ',node('b','',row.values[i].toFixed(2)+(label.endsWith('%')?'%':'')));
      parts.append(sub);
    });
  });
  $('hint').textContent=body.rows.length+' / '+values.length+' 条成绩';
  return body.rows.length?table:node('p','empty','当前分榜没有找到该方法或团队。');
}
function initExplorer(section){
  $('library').hidden=true;
  $('explorer').hidden=false;
  const boards=section==='boards', dataset=section==='datasets';
  const heading=boards?'排行榜':dataset?'数据集':'评测基准';
  document.querySelector('h1').textContent=heading;
  document.title=heading+' · 具身研究雷达';
  const rows=data.resources[section]||[];
  const count=data.boards.reduce((n,b)=>n+b.rows.length,0);
  $('stats').textContent=boards?data.boards.length+' 个分榜 · '+count+' 条成绩 · 按评测协议独立排序':
    rows.length+' 个精选'+heading+' · '+(dataset?'查看数据来源、采集方式和使用说明':'比较评测任务、运行环境和指标');
  $('q').placeholder=boards?'在当前分榜搜索方法或团队':'搜索项目、任务或数据类型';
  $('q').value=params.get('q')||'';
  $('domain').hidden=$('environment').hidden=boards;
  $('board').hidden=$('metric').hidden=!boards;
  const selectedBoard=()=>data.boards.find(b=>b.id===$('board').value);
  function metrics(first) {
    optionList('metric',selectedBoard().metrics.map((m,i)=>[m,String(i)]),first);
  }
  if(boards){
    if(!data.boards.length){
      $('explorer').textContent='暂时没有可用的榜单数据，请稍后再试。';
      return;
    }
    optionList('board',data.boards.map(b=>[b.name,b.id]),params.get('board'));
    metrics(params.get('metric'));
    const failed=data.issues.filter(i=>i.endsWith('排行榜'));
    if(failed.length){
      $('warning').hidden=false;
      $('warning').textContent=failed.join('、')+' 更新失败。有历史数据的分榜沿用上次成绩。';
    }
  }else{
    for(const [id,label] of [['domain','全部方向'],['environment','全部环境']]){
      const options=[...new Set(rows.map(r=>r[id]))].map(s=>[s,s]);
      optionList(id,[[label,''],...options],params.get(id));
    }
  }
  function draw(){
    const query=new URLSearchParams({tab:section});
    for(const id of boards?['q','board','metric']:['q','domain','environment']){
      if($(id).value) query.set(id,$(id).value);
    }
    history.replaceState(null,'',location.pathname+'?'+query);
    $('reset-explore').hidden=!($('q').value||$('domain').value||$('environment').value);
    const words=$('q').value.trim().split(/\s+/).map(normal);
    const result=$('matches');
    if(boards){
      const b=selectedBoard();
      $('protocol').replaceChildren(node('p','',b.protocol),link('官方榜单 ↗',b.source),
        node('span','stamp','来源更新 '+b.updated),
        node('span','stamp',(b.stale?'缓存日期 ':'最近核对 ')+b.success));
      result.replaceChildren(leaderboard(b,Number($('metric').value),words));
    } else {
      const filtered=rows.filter(r=>
        (!$('domain').value||r.domain===$('domain').value)&&
        (!$('environment').value||r.environment.includes($('environment').value))&&
        words.every(w=>normal([r.name,r.description,r.domain,r.environment,...r.features,...(r.aliases||[])].join(' ')).includes(w)));
      const type=dataset?'数据集':'基准评测';
      $('protocol').replaceChildren('精选目录由维护者整理。',internal('查看最新'+type+'论文 →',{track:type}));
      $('hint').textContent='共 '+filtered.length+' 个项目';
      result.replaceChildren(...filtered.map(directoryRow));
      if(!filtered.length) result.append(node('p','empty','没有匹配项目，请调整条件。'));
    }
  }
  $('q').oninput=draw;
  $('domain').onchange=$('environment').onchange=$('metric').onchange=draw;
  $('board').onchange=()=>{metrics();$('q').value='';draw();};
  $('reset-explore').onclick=()=>{$('domain').value=$('environment').value=$('q').value='';draw();};
  draw();
}
