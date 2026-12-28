const {renderCards, formatArticleOpening, addCategoryIcon} = (() => {
const sectionIcons={
'Favorites':'M12 2.5l3 6.1 6.7 1-4.85 4.7L18 21l-6-3.15L6 21l1.15-6.7L2.3 9.6l6.7-1z',
'Understanding each other':'M2 8a6 6 0 1 1 3.2 5.3L2 14l.8-3A6 6 0 0 1 2 8ZM10.4 16.3a6 6 0 0 0 8.4 4.0L22 21l-.8-3a6 6 0 0 0-4.7-9',
'Things to try':'M9 3h6M10 3v6l-6 10a1.5 1.5 0 0 0 1.3 2.2h13.4A1.5 1.5 0 0 0 20 19L14 9V3M7 14h10',
'Making it easier to contribute':'M3 5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9l-6 4v-4a2 2 0 0 1-1-2zM12 6.5v7M8.5 10h7',
'Getting better at figuring things out':'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0ZM15 15l6 6',
'Working better across boundaries':'M9 14a5 5 0 0 0 7 .1l4-4a4.5 4.5 0 0 0-6.4-6.4l-2 2M15 10a5 5 0 0 0-7-.1l-4 4a4.5 4.5 0 0 0 6.4 6.4l2-2',
'Further reading & resources':'M3 4v16M7 4v16M11 4v16M15 5l5 15'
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
function formatArticleOpening(root, page, title, descriptions) {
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
}

function renderCards(welcome, descriptions) {
  if(!welcome.isConnected)return;
  const d=document;
  const quote=welcome.querySelector('.accent-quote');
  welcome.id='library';
  welcome.innerHTML='<header><a class="brand" href="#"><img class="brand-icon" src="'+d.querySelector("#sidebar .brand-icon").src+'" alt=""><span>learnings.team</span></a><span class="progress-note"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M10.3 4a2 2 0 0 1 3.4 0l8.4 14.5a2 2 0 0 1-1.7 3H3.6a2 2 0 0 1-1.7-3Z M12 9v5m0 3v.2"/></svg>work in progress — all feedback is much appreciated</span></header><h1>What helps creative teams thrive?</h1><p class="lead">A collection of ideas and practical tools about culture, collaboration, and learning. For anyone who wants to make creative work better.</p><div class="view-controls"><div class="layouts" role="group" aria-label="Page layout"><button data-layout="cards"><svg aria-hidden="true" viewBox="0 0 16 16"><path d="M1 1h5v5H1zM10 1h5v5h-5zM1 10h5v5H1zM10 10h5v5h-5z"/></svg>Cards</button><button data-layout="list"><svg aria-hidden="true" viewBox="0 0 16 16"><path d="M1 3h1m3 0h10M1 8h1m3 0h10M1 13h1m3 0h10"/></svg>List by topic</button></div><label class="wip-toggle"><input type="checkbox" autocomplete="off"><span class="wip-switch" aria-hidden="true"></span>Show WIP pages</label></div><div id="grid"></div>';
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
  welcome.querySelector('.lead').after(intro);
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
  const includeWip=welcome.querySelector('.wip-toggle input');
  includeWip.onchange=()=>setShowWip(includeWip.checked);
  const pages=[...d.querySelectorAll('#nav a[data-path]')].filter(a=>a.hash!=='#why-this-exists');
  const order=new Map([...descriptions.keys()].map((name,i)=>[name,i]));
  const rank=card=>order.get(card.name.toLowerCase()) ?? order.size;
  const topicsPresent=new Set();
  const cards=pages.map(page=>{
   const draft=draftFor(page.dataset.path);
   const name=draft?.name ?? page.textContent.trim();
   const category=page.closest('.folder').querySelector('.folder-title')?.textContent.trim().toLowerCase();
   const [label,color,lightColor,path]=topics[category]||[category||'Other',...topics.resources.slice(1)];
   topicsPresent.add(label);
   return {page,name,label,category,color,lightColor,path,draft};
  });
  function tile(item){
   const {page,name,label,path}=item;
   const card=d.createElement('a');
   card.href=page.hash;card.className='tile';card.dataset.topic=label;
   setTone(card,item);
   if(layout==='cards'){
     card.innerHTML='<span class="category"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+path+'"/></svg></span>';
     card.firstChild.append(label);
   }
   function line(cls,text){
     const span=d.createElement('span');
     span.className=cls;
     span.textContent=text;
     card.append(span);
   }
   line('title',name==='links & resource'?'Links & resources':name[0].toUpperCase()+name.slice(1));
   if(item.draft){
     const badge=d.createElement('span');
     badge.className='draft-badge'+(item.draft.earlyDraft?' early':'');
     badge.textContent=item.draft.earlyDraft?'Early draft':'Work in progress';
     card.lastElementChild.append(badge);
   }
   line('question',descriptions.get(name.toLowerCase())||'');
   if(layout==='cards')line('read','Read more');
   card.onclick=e=>{
     if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
     // Back restores this visit. The site title creates a fresh home entry.
     history.replaceState({...history.state,homeScroll:window.scrollY},'');
     // Open the outline without overwriting the reader's saved sidebar choice.
     preferChapters=true;
   };
   return card;
  }
  // The sidebar supplies subjects. The unfiltered card view groups pages by purpose.
  const purposes=[
    ['Understanding each other',[
      'people are doing the best they can with what they have','motivation','clear is kind',
      'universal human needs','conflict avoidance','how to listen'
    ]],
    ['Things to try',[
      'distributed decision-making','helping others grow','helping others solve problems',
      'logging decisions','understanding the problem','how to fail'
    ]],
    ['Making it easier to contribute',[
      'building psychological safety','lowering the bar for participation','courage is contagious'
    ]],
    ['Getting better at figuring things out',[
      'a learning mindset','challenging our thinking','emergent facilitation',
      'what makes a good question','start with the users','what are we accidentally automating away?'
    ]],
    ['Working better across boundaries',[
      'rigid teams vs teaming','cross team connectors','the hidden cost of complexity'
    ]],
    ['Further reading & resources',['links & resource']]
  ];
  function addSection(label,items){
    if(!items.length)return;
    const section=d.createElement('section');
    const heading=d.createElement('h2');
    if(layout==='list'){
      heading.className='category';
      addCategoryIcon(heading,items[0].category);
    }else if(sectionIcons[label]){
      heading.innerHTML='<svg class="section-icon" aria-hidden="true" viewBox="0 0 24 24"><path d="'+sectionIcons[label]+'"/></svg>';
    }
    heading.append(label);
    const group=d.createElement('div');
    group.className='tiles';
    for(const item of items)group.append(tile(item));
    section.append(heading,group);
    grid.append(section);
  }
  cards.sort((a,b)=>rank(a)-rank(b));
  const published=cards.filter(item=>!item.draft);
  function showPurposes(visible){
    const favorites=published.slice(0,6);
    addSection('Favorites',favorites);
    const remaining=new Map(visible.map(item=>[item.name.toLowerCase(),item]));
    for(const item of favorites)remaining.delete(item.name.toLowerCase());
    for(const [label,names] of purposes){
      const items=[];
      for(const name of names){
        const item=remaining.get(name);
        if(!item || (label==='Things to try' && item.draft))continue;
        items.push(item);
        remaining.delete(name);
      }
      addSection(label,items);
    }
    // Keep newly indexed pages discoverable until assigned to a section.
    addSection('More to explore',[...remaining.values()]);
  }
  let layout=history.state?.homeLayout==='list'?'list':'cards';
  const switches=welcome.querySelectorAll('[data-layout]');
  for(const button of switches){
    button.onclick=()=>{
      layout=button.dataset.layout;
      apply();
      history.replaceState({...history.state,homeLayout:layout},'');
    };
  }
  welcome.addEventListener('wipchange',apply);
  function apply(){
   includeWip.checked=showWip;
   const visible=showWip?cards:published;
   grid.dataset.layout=layout;
   for(const button of switches)button.setAttribute('aria-pressed',button.dataset.layout===layout);
   grid.replaceChildren();
if(layout==='cards')showPurposes(visible);
   else for(const label of topicsPresent)addSection(label,visible.filter(item=>item.label===label));
  }
  // An empty hash may already be active, so the home link won't always rerender.
  welcome.querySelector('.brand').onclick=e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    e.preventDefault();
    window.scrollTo(0,0);
    history.replaceState({...history.state,homeScroll:0},'');
  };
  apply();window.scrollTo(0,history.state?.homeScroll ?? 0);
 }
return {renderCards, formatArticleOpening, addCategoryIcon};
})();
