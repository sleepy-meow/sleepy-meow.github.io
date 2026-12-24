const renderCards = (() => {
const questions={
 'developer user experience':'What if we put as much thought into the tools we work with as the products we make?',
 'designing for information flow':'How does a discovery on one team reach the people who could use it?',
 'feeling safe and trusted':'What might a quiet room be costing your team?',
 'cross team connectors':'Who holds the pieces together when work crosses team boundaries?',
 'people are doing the best they can with what they have':'What would we see if we knew what someone was up against?',
 'how to come up with big ideas':'What if the ingredients for a great idea are spread across several people?',
 'a learning mindset':'How do you plan work when you’re still figuring out what works?',
 'how to fail':'Which mistakes should we prevent, and which are worth making?',
 'challenging our thinking':'How do you spot the assumptions you’ve stopped questioning?',
 'building psychological safety':'What do people learn from how you respond to bad news?',
 'lowering the bar for participation':'How polished does an idea have to be before someone will share it?',
 'courage is contagious':'What changes when a second person speaks up?',
 'clear is kind':'How can a well-meant attempt to soften feedback leave someone guessing?',
 'feedback without ownership':'What can you do with feedback when you can’t ask the person who gave it?',
 'feedback checklists':'What’s worth checking before a difficult conversation?',
 'understanding the problem':'How do we know we’re solving the right problem?',
 'emergent facilitation':'Who can help a conversation along when nobody is leading it?',
 'start with the users':'What can you learn from watching someone work that you’d miss by asking?',
 'rigid teams vs teaming':'What happens when the problem needs a different mix of people?',
 'the hidden cost of complexity':'Why does a small change sometimes take so much coordination?',
 'leadership without authority':'How do you lead when nobody reports to you?',
 'helping others grow':'What does growth look like when a promotion isn’t the next step?',
 'distributed decision-making':'Who has the knowledge and context to make this decision?',
 'logging decisions':'Will we remember why this choice made sense six months from now?',
 'motivation':'What makes it easier to get absorbed in the work?',
 'conflict avoidance':'What happens to disagreements that never make it into the room?',
 'how to listen':'Can you stay with someone’s discomfort without trying to fix it?',
 'helping others solve problems':'When is a good question more useful than an answer?',
 'links & resource':'Where can you find books and tools to explore these ideas further?'
};
const topics={
 'learning & creativity':['Learning & creativity','#e7ba86','M9 18h6m-5 3h4M8 15c0-2-3-3-3-7a7 7 0 0 1 14 0c0 4-3 5-3 7Z'],
 'psychological safety':['Psychological safety','#a2c6af','M12 2 3 6v5q0 7 9 11 9-4 9-11V6Z M8 12l3 3 5-6'],
 'feedback':['Feedback','#c2b2dc','M3 4h18v13H9l-6 4Z M7 9h10M7 12h6'],
 'designing ways of working':['Ways of working','#efb195','M3 3h7v7H3zM14 14h7v7h-7zM14 6h4v4M6 14v4h4'],
 'breaking down silos':['Collaboration','#96c8cf','M15 12a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0M22 12a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0'],
 'leadership & decision-making':['Leadership','#dcb0a9','M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M16 8l-3 6-5 2 3-6Z'],
 'understanding behavior':['Behaviour','#cabf94','M12 3a4 4 0 1 1 0 8 4 4 0 0 1 0-8M4 21a8 7 0 0 1 16 0'],
 'resources':['Resources','#b4bfc8','M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14']
};
let filter='All', lastScroll=0;
return function renderCards(welcome) {
  const d=document;
  const story=welcome.querySelector('.story'),quote=welcome.querySelector('.accent-quote');
  const favourites=[...welcome.querySelectorAll('.callout a[href^="#"]')].map(a=>a.hash);
  welcome.id='library';
  welcome.innerHTML='<header><a class="brand" href="#"><img class="brand-icon" src="'+d.querySelector("#sidebar .brand-icon").src+'" alt=""><span>learnings.team</span></a><span class="progress-note"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M10.3 4a2 2 0 0 1 3.4 0l8.4 14.5a2 2 0 0 1-1.7 3H3.6a2 2 0 0 1-1.7-3Z M12 9v5m0 3v.2"/></svg>work in progress, still writing &amp; revising these notes</span><a href="#why-this-exists">Why this exists ↗</a></header><h1>What helps creative teams thrive?</h1><p class="lead">A collection of ideas and practical tools about culture, collaboration, and learning. Pick a question that resonates with you.</p><div id="filters" role="group" aria-label="Filter by topic"></div><div id="grid"></div><footer></footer>';
  const grid=welcome.querySelector('#grid'),filters=welcome.querySelector('#filters');
  if(quote){
    quote.classList.add('sea-quote');
    quote.insertAdjacentHTML('afterbegin',`<svg viewBox="0 0 220 92" aria-hidden="true">
 <g><path d="M24 28q6-1 9 3 1-5 8-7m1-8q4 0 6 3 2-4 6-4M166 28q4 0 6 3 2-4 6-4"/></g>
 <circle cx="142" cy="42" r="20" stroke="none" fill="currentColor" opacity=".22"/>
 <g opacity=".62">
  <path d="M10 60h48m4 0h23m38 0h94M6 69h11m23 7h8M132 73h12m-22 6h19M179 66h27"/>
  <path d="M33 66q6-3 12 0t12 0 12 0M76 66q7-3 14 0t14 0 14 0 14 0M138 66q6-3 12 0t12 0 12 0M59 72q6-3 12 0t12 0M92 72q6-3 12 0t12 0M155 72q6-3 12 0t12 0 12 0M84 78q5-2 10 0t10 0"/>
 </g>
<g transform="translate(89 62) scale(.85) translate(-102 -62)">
 <path fill="currentColor" stroke="none" d="M65 52Q96 58 130 51L117 62H78L71 59Z M70 32L83 30 82 39 68 41Z M68 43 82 41 82 51 65 49Z M89 15 101 15 103 23 87 23Z M86 25H103L106 36 84 36Z M85 38H105L108 51H83Z M110 25H119L122 35H108Z M109 37H122L125 48 110 50Z M121 30 134 49 127 48Z"/>
 <path d="M76 22V54M95 6V55M115 17V55M95 7q-6-3-15 1l5 2-5 3q8-4 15-2M76 23l-8 3 8 1M115 18l-7 2 7 1M122 54l17-6M76 28 95 11 115 22"/>
 <path d="M79 57Q100 60 120 56" stroke="var(--bg,#242424)" opacity=".65"/>
</g>
</svg>`);
    welcome.querySelector('.lead').after(quote);
  }
  if(story)welcome.querySelector('footer').append(story);
  const pages=[...d.querySelectorAll('#nav a[data-path]:not(.draft)')].filter(a=>a.hash!=='#why-this-exists');
  const rank=a=>favourites.includes(a.hash)?favourites.indexOf(a.hash):100;
  const counts=new Map();
  for(const page of pages.sort((a,b)=>rank(a)-rank(b))){
   const name=page.textContent.trim(),category=page.closest('.folder').querySelector('.folder-title')?.textContent.trim().toLowerCase();
   const [label,color,path]=topics[category]||[category||'Other',...topics.resources.slice(1)];
   counts.set(label,(counts.get(label)||0)+1);
   const card=d.createElement('a');
   card.href=page.hash;card.className='tile';card.dataset.topic=label;
   card.style.setProperty('--tone','color-mix(in srgb,'+color+' 62%,var(--heading))');
   card.innerHTML='<span class="category"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+path+'"/></svg></span><span class="title"></span><span class="question"></span><span class="read">Read more</span>';
   card.firstChild.append(label);
   card.children[1].textContent=name==='links & resource'?'Links & resources':name[0].toUpperCase()+name.slice(1);
   card.children[2].textContent=questions[name]||'';
   card.onclick=e=>{
     if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
     lastScroll=window.scrollY;
     // Open the outline without overwriting the reader's saved sidebar choice.
     preferChapters=true;
   };
   grid.append(card);
  }
  if(!counts.has(filter))filter='All';
  function apply(){
   for(const button of filters.children)button.setAttribute('aria-pressed',button.dataset.label===filter);
   for(const card of grid.children)card.hidden=filter!=='All'&&card.dataset.topic!==filter;
  }
  for(const [label,total] of [['All',pages.length],...counts]){
   const button=d.createElement('button');button.dataset.label=label;button.textContent=label;
   const n=d.createElement('span');n.textContent=total;button.append(n);
   button.onclick=()=>{filter=label;apply()};filters.append(button);
  }
  apply();window.scrollTo(0,lastScroll);
 }
})();
