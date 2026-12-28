const {renderCards, formatArticleOpening, addCategoryIcon, articleMetadata} = (() => {
const sectionIcons={
'Favorites':'M12 2.5l3 6.1 6.7 1-4.85 4.7L18 21l-6-3.15L6 21l1.15-6.7L2.3 9.6l6.7-1z',
'All pages':'M3 5.5h1.5M3 12h1.5M3 18.5h1.5M9 5.5h12M9 12h12M9 18.5h12'
};
const topics={
 'learning & creativity':['Learning & creativity','#e7ba86','#845000','M9 18h6m-5 3h4M8 15c0-2-3-3-3-7a7 7 0 0 1 14 0c0 4-3 5-3 7Z'],
 'psychological safety':['Psychological safety','#a2c6af','#246046','M12 2 3 6v5q0 7 9 11 9-4 9-11V6Z M8 12l3 3 5-6'],
 'feedback':['Feedback','#c2b2dc','#6c468d','M3 4h18v13H9l-6 4Z M7 9h10M7 12h6'],
 'designing ways of working':['Designing ways of working','#efb195','#97431e','M3 3h7v7H3zM14 14h7v7h-7zM14 6h4v4M6 14v4h4'],
 'breaking down silos':['Breaking down silos','#96c8cf','#006276','M15 12a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0M22 12a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0'],
 'leadership & decision-making':['Leadership & decision-making','#dcb0a9','#963556','M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M16 8l-3 6-5 2 3-6Z'],
 'understanding behavior':['Understanding behaviour','#cabf94','#705828','M12 3a4 4 0 1 1 0 8 4 4 0 0 1 0-8M4 21a8 7 0 0 1 16 0'],
 'conversations & facilitation':['Conversations & facilitation','#9cc7dd','#35637d','M3 4h18v12H9l-6 5zM7 8h10M7 12h6'],
 'resources':['Resources','#b4bfc8','#415979','M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14']
};
function setTone(element,{color,lightColor}){
  element.style.setProperty('--light-tone',lightColor);
  element.style.setProperty('--tone','color-mix(in srgb,'+color+' 62%,var(--heading))');
}
function addCategoryIcon(heading, category) {
  const [,color,lightColor,path]=topics[category.trim().toLowerCase()] || topics.resources;
  setTone(heading,{color,lightColor});
  heading.insertAdjacentHTML('afterbegin','<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+path+'"/></svg>');
}
// Only consume a standalone opening line. Keep headings and inline tags intact.
function articleMetadata(body) {
  const match=body.match(/^\s*#[\p{L}\p{N}_/-]+(?:[ \t]+#[\p{L}\p{N}_/-]+)*[ \t]*(?:\r?\n|$)/u);
  if(!match)return {body,labels:[]};
  const tags=new Set(match[0].trim().split(/\s+/));
  return {body:body.slice(match[0].length),labels:[...tags].map(t=>t.slice(1).replaceAll('-',' '))};
}

function formatArticleOpening(root, page, title, descriptions, labels=[]) {
  const heading=root.querySelector('.page-title');
  const category=page?.closest('.folder')?.querySelector('.folder-title')?.textContent.trim().toLowerCase();
  const topic=topics[category];
  const header=document.createElement('header');
  header.className='article-opening';
  heading.before(header);
  if(category){
    const kicker=document.createElement('div');
    kicker.className='article-topic';
    kicker.textContent=topic?.[0] || category;
    addCategoryIcon(kicker,category);
    header.append(kicker);
  }
  header.append(heading);
  const description=descriptions.get(title.trim().toLowerCase());
  if(description){
    const subtitle=document.createElement('p');
    subtitle.textContent=description;
    header.append(subtitle);
  }
  const minutes=page?.dataset?.readingMinutes;
  if(!minutes && !labels.length)return;
  const meta=document.createElement('div');
  meta.className='reading-meta';
  if(minutes){
    const time=document.createElement('span');
    time.className='reading-time';
    time.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>';
    time.append(minutes+' min read');
    meta.append(time);
  }
  if(labels.length){
    const tags=document.createElement('div');
    tags.className='reading-labels';
    for(const label of labels){
      const tag=document.createElement('span');
      tag.textContent=label;
      tags.append(tag);
    }
    meta.append(tags);
  }
  header.append(meta);
}

function renderCards(welcome, descriptions) {
  if(!welcome.isConnected)return;
  const d=document;
  const quote=welcome.querySelector('.accent-quote');
  welcome.id='library';
  welcome.innerHTML='<header><a class="brand" href="#"><img class="brand-icon" src="'+d.querySelector("#sidebar .brand-icon").src+'" alt=""><span>learnings.team</span></a><span class="progress-note"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M10.3 4a2 2 0 0 1 3.4 0l8.4 14.5a2 2 0 0 1-1.7 3H3.6a2 2 0 0 1-1.7-3Z M12 9v5m0 3v.2"/></svg>work in progress — all feedback is much appreciated</span></header><h1>What helps creative teams thrive?</h1><p class="lead">A collection of ideas and practical tools about culture, collaboration, and learning. For anyone who wants to make creative work better.</p><div id="grid"></div>';
  const grid=welcome.querySelector('#grid');
  if(quote){
    quote.classList.add('sea-quote');
    quote.insertAdjacentHTML('afterbegin',`<svg viewBox="0 0 220 92" aria-hidden="true">
 <g><path d="M24 28q6-1 9 3 1-5 8-7m1-8q4 0 6 3 2-4 6-4M166 28q4 0 6 3 2-4 6-4"/></g>
 <g opacity=".62">
  <path d="M10 60q8-.45 16 0t16 0 16 0M123 60q10-.45 20 0t20 0"/>
  <path d="M33 65q4-.95 8 0t8 0 8 0M68 65q4-.95 8 0t8 0 8 0M99 65q4-.95 8 0t8 0 8 0M138 65q4-.95 8 0"/>
  <path d="M56 71q6-1.6 12 0t12 0M92 71q6-1.6 12 0t12 0M74 79q8-2.4 16 0t16 0"/>
  <path d="M6 69h11M40 76h8M132 73h12"/>
 </g>
<g transform="translate(89 62) scale(.85) translate(-102 -62)">
 <path fill="currentColor" stroke="none" d="M65 52Q96 58 130 51L117 62H78L71 59Z M70 32L83 30 82 39 68 41Z M68 43 82 41 82 51 65 49Z M89 15 101 15 103 23 87 23Z M86 25H103L106 36 84 36Z M85 38H105L108 51H83Z M110 25H119L122 35H108Z M109 37H122L125 48 110 50Z M121 30 134 49 127 48Z"/>
 <path d="M76 22V54M95 6V55M115 17V55M95 7q-6-3-15 1l5 2-5 3q8-4 15-2M76 23l-8 3 8 1M115 18l-7 2 7 1M122 54l17-6M76 28 95 11 115 22"/>
 <path d="M79 57Q100 60 120 56" stroke="var(--bg,#242424)" opacity=".65"/>
</g>
</svg>`);
    welcome.querySelector('.lead').after(quote);
  }
  const intro=d.createElement('details');
  intro.className='home-intro';
  intro.innerHTML='<summary>Why this exists</summary><div aria-live="polite"></div>';
  const introLine=d.createElement('div');
  introLine.className='intro-line';
  introLine.append(intro);
  welcome.querySelector('.lead').after(introLine);
  const copy=intro.querySelector('div');
  async function loadIntro(){
    if(!intro.open)return;
    intro.removeEventListener('toggle',loadIntro);
    copy.textContent='Loading…';
    try{
      const response=await fetch('learnings/about.md',{cache:'no-cache'});
      if(!response.ok)throw Error(response.status);
      const markdown=stripComments(await response.text()).trim();
      if(!markdown)throw Error('Empty introduction');
      copy.innerHTML=DOMPurify.sanitize(marked.parse(markdown));
      copy.querySelector(':scope > blockquote')?.classList.add('story');
      for(const link of copy.querySelectorAll('a[href^="http"]')){
        link.target='_blank';
        link.rel='noopener noreferrer';
      }
    }catch{
      copy.innerHTML='<a href="#why-this-exists">Read the full article ↗</a>';
      intro.addEventListener('toggle',loadIntro);
    }
  }
  intro.addEventListener('toggle',loadIntro);
  // The index follows sidebar order. Only Favorites uses the order in cards.md.
  const published=[];
  const groups=new Map();
  for(const page of d.querySelectorAll('#nav a[data-path]:not(.draft)')){
    if(page.hash==='#why-this-exists')continue;
    const name=page.textContent.trim();
    const category=page.closest('.folder').querySelector('.folder-title')?.textContent.trim().toLowerCase();
    const label=topics[category]?.[0] || category || 'Other';
    const item={page,name,category:category || '',label};
    published.push(item);
    if(!groups.has(label))groups.set(label,[]);
    groups.get(label).push(item);
  }

  function pageLink({page,name,category,label},view='row'){
    const card=view!=='row';
    const link=d.createElement('a');
    link.href=page.hash;
    link.className=card?'tile':'row';
    function line(text,cls){
      const span=d.createElement('span');
      if(cls)span.className=cls;
      span.textContent=text;
      link.append(span);
      return span;
    }
    if(view==='favorites'){
      const badge=line(label,'category');
      addCategoryIcon(badge,category);
    }
    if(card){
      const [,color,lightColor]=topics[category] || topics.resources;
      setTone(link,{color,lightColor});
    }
    const title=name==='links & resource'?'Links & resources':name[0].toUpperCase()+name.slice(1);
    line(title,card?'title':'');
    const subtitle=descriptions.get(name.toLowerCase());
    if(subtitle)line(subtitle,card?'question':'');
    link.onclick=e=>{
      if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
      history.replaceState({...history.state,homeScroll:window.scrollY},'');
      preferChapters=true;
    };
    return link;
  }

  const order=new Map([...descriptions.keys()].map((name,i)=>[name,i]));
  const rank=item=>order.get(item.name.toLowerCase()) ?? order.size;
  const favorites=published.sort((a,b)=>rank(a)-rank(b)).slice(0,6);
  const choices=d.createElement('div');
  choices.id='choices';
  choices.setAttribute('role','group');
  choices.setAttribute('aria-label','Filter cards by topic');
  grid.before(choices);
  const tiles=d.createElement('div');
  tiles.className='tiles';
  tiles.setAttribute('aria-live','polite');
  grid.append(tiles);

  function selectTopic(label){
    const filtered=groups.has(label);
    const items=filtered?groups.get(label):favorites;
    for(const button of choices.children){
      button.setAttribute('aria-pressed',String(button.value===(filtered?label:'')));
    }
    tiles.classList.toggle('filtered',filtered);
    tiles.replaceChildren(...items.map(item=>pageLink(item,filtered?'topic':'favorites')));
  }
  for(const label of ['',...groups.keys()]){
    const button=d.createElement('button');
    button.type='button';
    button.value=label;
    if(!label)button.innerHTML='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+sectionIcons.Favorites+'"/></svg>';
    button.append(label || 'Favorites');
    button.onclick=()=>{
      selectTopic(label);
      history.replaceState({...history.state,homeTopic:label,homeScroll:window.scrollY},'');
    };
    choices.append(button);
  }
  selectTopic(history.state?.homeTopic);

  const index=d.createElement('section');
  index.id='all';
  const indexTitle=d.createElement('h2');
  indexTitle.innerHTML='<svg class="section-icon" aria-hidden="true" viewBox="0 0 24 24"><path d="'+sectionIcons['All pages']+'"/></svg>All pages';
  index.append(indexTitle);
  grid.append(index);
  const jump=d.createElement('button');
  jump.type='button';
  jump.id='shortcut';
  jump.innerHTML='Go to page list <span aria-hidden="true">↓</span>';
  jump.onclick=()=>{
    indexTitle.tabIndex=-1;
    indexTitle.focus({preventScroll:true});
    index.scrollIntoView({block:'start'});
  };
  introLine.append(jump);
  for(const [label,items] of groups){
    const heading=d.createElement('h3');
    heading.className='category topic';
    heading.textContent=label;
    addCategoryIcon(heading,items[0].category);
    index.append(heading);
    for(const item of items)index.append(pageLink(item));
  }
  // An empty hash may already be active, so the home link won't always rerender.
  welcome.querySelector('.brand').onclick=e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    e.preventDefault();
    selectTopic('');
    window.scrollTo(0,0);
    history.replaceState({...history.state,homeTopic:'',homeScroll:0},'');
  };
  window.scrollTo(0,history.state?.homeScroll ?? 0);
 }
return {renderCards, formatArticleOpening, addCategoryIcon, articleMetadata};
})();
