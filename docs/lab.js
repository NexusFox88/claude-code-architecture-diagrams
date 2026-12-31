const el = id => document.getElementById(id)
const cases = {
  cloud: {
    title:'Can reports leave the primary?', color:'#111224', guide:'guides/claude-code-architecture-diagram',
    intro:'Only reports can tolerate stale reads. Follow the change from the first draft through a Studio save to the reviewed proposal.',
    steps:[
      ['Draft','current','Orders and Reports share the writer. The replica only receives replication.','Reports → Primary'],
      ['Studio save','studio','A teammate moved Reports and renamed it Insights. This saved position is locked.','Insights → Primary'],
      ['Move reads','proposed','Insights reads from the replica. Orders still writes to Primary. Four other routes stayed put.','− Insights → Primary\n+ Insights → Replica']
    ]
  },
  office: {
    title:'Which jack moves with C17?', color:'#f4f5f2', guide:'solutions/office-network',
    intro:'Build 02 needs a new uplink. Both switch ports are assumed to be on VLAN 30. Switch views to check the port change against the rack layout.',
    steps:[
      ['Before','before','The orange cable starts at Access A. Keep the rack uplinks intact.','Access A · 08 → Build 02 · eth0'],
      ['Move cable','office-network','Only C17 moves. Eight routes are preserved. Check the VLAN and connectivity on site.','Access B · 08 → Build 02 · eth0']
    ]
  },
  aws: {
    title:'Does a write stay in Zone B?', color:'#fff', guide:'guides/agent-isometric-cloud-architecture',
    intro:'Follow a request served by Web B. Switch to plan view to inspect the endpoints.',
    steps:[
      ['Write','aws-dual-az','API B crosses the zone boundary to reach the primary in Zone A.','Web B → API B → RDS primary'],
      ['Replication','aws-dual-az','The dashed line carries synchronous replication. The standby is not a read endpoint.','RDS primary → Standby']
    ]
  },
  sql: {
    title:'Why did the agent return $90?', color:'#f6f5ec', guide:'examples/langchain-sql-agent',
    intro:'Two $30 orders contain tea. One has two tea lines. All three queries compile. Compare the SQLite results after the orange check.',
    steps:[]
  }
}
const queries = await (await fetch('queries.json')).json()
cases.sql.steps = queries.map(q=>[q.name,'langchain-sql-agent',q.why,q.sql+'\n\nResult  $'+q.total])
let key, step, view
// Style the actual renderer paths in a temporary image. The downloadable SVG stays intact.
let generation=0, highlighted
async function showPlate(src){
  const id=++generation
  const plate=el('plate')
  if(highlighted) URL.revokeObjectURL(highlighted)
  highlighted=null
  plate.src=src
  if(key!=='aws') return
  const filter=step ? '[data-from="db"][data-to="standby"]' :
    '[data-from="web_b"][data-to="api_b"], [data-from="api_b"][data-to="db"]'
  const raw=await (await fetch(src)).text()
  if(id!==generation) return
  const svg=new DOMParser().parseFromString(raw,'image/svg+xml')
  for(const edge of svg.querySelectorAll('path[data-connector]')){
    if(edge.matches(filter)){
      edge.setAttribute('stroke',step?'#7539bc':'#c44500')
      edge.setAttribute('stroke-width','7')
    }else edge.setAttribute('opacity','.32')
  }
  highlighted=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}))
  plate.src=highlighted
}

function paint(){
  const item=cases[key]
  const [label,file,detail,proof]=item.steps[step]
  const base=key+'/'+file
  const src=base+'-'+view+'.svg'
  el('detail').textContent=detail
  el('proof').textContent=proof
  el('download').href=base+'.isotopo.json'
  el('stage').style.setProperty('--paper',item.color)
  el('stage').href=el('full').href=src
  showPlate(src)
  el('plate').alt=item.title+' — '+label+'. '+detail
  el('guide').href='https://iso-topology.beauty/'+item.guide
  for(const id of ['iso','top']) el(id).setAttribute('aria-pressed',id===view)
  Array.from(el('steps').children).forEach((b,i)=>b.setAttribute('aria-pressed',i===step))
  document.querySelector('figcaption').textContent=key==='sql'?'SQLite replay · the agent path stays fixed.':key==='aws'?'Two paths through the same deployment.':'Two projections of one editable project.'
}
function openExample(){
  const slug=location.hash.slice(1)
  key=Object.hasOwn(cases,slug)?slug:'cloud'
  step=0
  view='iso'
  const item=cases[key]
  document.querySelector('h1').textContent=item.title
  el('intro').textContent=item.intro
  document.querySelectorAll('nav a').forEach(a=>{
    if(a.hash==='#'+key) a.setAttribute('aria-current','page')
    else a.removeAttribute('aria-current')
  })
  el('steps').replaceChildren(...item.steps.map(([text],i)=>{
    const b=document.createElement('button')
    b.textContent=text
    b.onclick=()=>{step=i;paint()}
    return b
  }))
  paint()
}
for(const id of ['iso','top']) el(id).onclick=()=>{view=id;paint()}
window.addEventListener('hashchange',openExample)
openExample()
