const wsid = 'ESTATE_CLIENT_001';
const formDiv = document.getElementById('form');
const resultPre = document.getElementById('result');
const toast = document.getElementById('toast');

const defaults = {
  spouse: 'Linda Johnson',
  children: 'David Johnson (35), Emily Carter (32)',
  grandchildren: 'Noah (8), Ava (5), Liam (2)',
  estate_goals: 'minimize_estate_tax, provide_education_funding, charitable_giving',
  current_documents: 'will_2020.pdf, trust_agreement.pdf',
  total_estate_value: '$4.2M'
};

const questions = [
  {id:'spouse', label:'Spouse name', type:'text'},
  {id:'children', label:'Children (comma separated, optionally with ages)', type:'text'},
  {id:'grandchildren', label:'Grandchildren (comma separated)', type:'text'},
  {id:'estate_goals', label:'Goals', type:'text', placeholder:'minimize_estate_tax, provide_education_funding'},
  {id:'current_documents', label:'Current documents (comma separated)', type:'text'},
  {id:'total_estate_value', label:'Total estate value', type:'text', placeholder:'$4.2M'},
];

function render(){
  formDiv.innerHTML = '';
  questions.forEach(q=>{
    const label = document.createElement('label');
    label.textContent = q.label;
    const input = document.createElement(q.type==='textarea'?'textarea':'input');
    input.id = q.id;
    input.placeholder = q.placeholder || '';
    if (defaults[q.id]) input.value = defaults[q.id];
    formDiv.appendChild(label);
    formDiv.appendChild(input);
  });
}

async function submit(){
  const payload = {
    family_structure: {
      spouse: document.getElementById('spouse').value || null,
      children: (document.getElementById('children').value||'').split(',').map(s=>s.trim()).filter(Boolean),
      grandchildren: (document.getElementById('grandchildren').value||'').split(',').map(s=>s.trim()).filter(Boolean),
    },
    estate_goals: (document.getElementById('estate_goals').value||'').split(',').map(s=>s.trim()).filter(Boolean),
    current_documents: (document.getElementById('current_documents').value||'').split(',').map(s=>s.trim()).filter(Boolean),
    total_estate_value: document.getElementById('total_estate_value').value || '$0'
  };
  const r = await fetch('/process/'+wsid, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)});
  const json = await r.json();
  resultPre.textContent = JSON.stringify(json, null, 2);
  toast.textContent = 'Submitted! Advisor dashboard will refresh automatically.';
}

document.getElementById('submit').addEventListener('click', submit);
render();
