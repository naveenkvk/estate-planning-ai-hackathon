const wsid = 'ESTATE_CLIENT_001';

function renderSankey(sk){
  const nodes = sk.nodes || [];
  const links = sk.links || [];
  const data = [{
    type: 'sankey',
    orientation: 'h',
    node: { label: nodes },
    link: {
      source: links.map(l => l.source),
      target: links.map(l => l.target),
      value: links.map(l => l.value)
    }
  }];
  const layout = { margin: {l:10, r:10, t:20, b:10} };
  Plotly.react('sankey', data, layout, {displayModeBar:false});
}

function renderConflicts(conflicts){
  const pre = document.getElementById('conflicts');
  pre.textContent = conflicts.map(c=>`• ${c.asset}: docs say "${c.document_says}" vs account "${c.account_says}"`).join('\n');
}

function hydrateDashboard(snapshot){
  const sankey = (snapshot.asset_mapping && snapshot.asset_mapping.sankey) || {nodes:[], links:[]};
  renderSankey(sankey);
  renderConflicts((snapshot.asset_mapping && snapshot.asset_mapping.beneficiary_conflicts) || []);
}

async function fetchInitial(){
  const r = await fetch('/process/'+wsid, {
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify({
      family_structure: {
        spouse:'Linda Johnson',
        children:['David Johnson (35)','Emily Carter (32)'],
        grandchildren:['Noah (8)','Ava (5)','Liam (2)']
      },
      estate_goals: ['minimize_estate_tax','provide_education_funding','charitable_giving'],
      current_documents: ['will_2020.pdf','trust_agreement.pdf'],
      total_estate_value: '$4.2M'
    })
  });
  const snapshot = await r.json();
  hydrateDashboard(snapshot);
}

function connectWS(){
  const status = document.getElementById('status');
  const proto = location.protocol === 'https:' ? 'wss' : 'ws';
  const ws = new WebSocket(`${proto}://${location.host}/ws/${wsid}`);

  ws.addEventListener('open', ()=> status.textContent = 'Live: connected');
  ws.addEventListener('message', (ev) => {
    try {
      const msg = JSON.parse(ev.data);
      if (msg.type === 'snapshot' && msg.data) {
        hydrateDashboard(msg.data);
      }
    } catch {}
  });

  ws.addEventListener('close', () => {
    status.textContent = 'Disconnected — retrying…';
    setTimeout(connectWS, 1500);
  });
}

async function main(){
  await fetchInitial();
  connectWS();
}

main();
