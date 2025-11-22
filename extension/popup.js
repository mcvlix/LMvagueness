async function analyze() {
  const prompt = document.getElementById('prompt').value;
  if (!prompt.trim()) return;
  
  document.getElementById('results').innerHTML = '<div class="loading">Analyzing...</div>';
  
  try {
    const res = await fetch('http://localhost:8000/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt })
    });
    const data = await res.json();
    
    const riskClass = data.risk_level === 'low' ? 'low' : data.risk_level === 'medium' ? 'medium' : 'high';
    const emoji = data.risk_level === 'low' ? '🟢' : data.risk_level === 'medium' ? '🟡' : '🔴';
    
    let html = `
      <div class="score ${riskClass}">${Math.round(data.score)}/100 ${emoji}</div>
      <div class="stat">Coverage: ${Math.round(data.coverage * 100)}%</div>
      <div class="stat">Words: ${data.word_count}</div>
      <div style="margin-top: 15px;">
        <strong>Fundamentals:</strong>
    `;
    
    data.fundamentals.forEach(f => {
      html += `<div class="fundamental ${f.met ? 'met' : 'missing'}">
        ${f.met ? '✓' : '✘'} ${f.name} (${Math.round(f.score)}%)
        ${!f.met ? `<br><small>${f.recommendation}</small>` : ''}
      </div>`;
    });
    
    if (data.quick_actions.length > 0) {
      html += `</div><div class="actions" style="margin-top: 15px;"><strong>Quick Fixes:</strong><ul>`;
      data.quick_actions.forEach(a => html += `<li>${a}</li>`);
      html += `</ul></div>`;
    }
    
    html += '</div>';
    document.getElementById('results').innerHTML = html;
  } catch (e) {
    document.getElementById('results').innerHTML = `<div style="color: red;">Error: ${e.message}<br><small>Make sure backend is running: uvicorn api.main:app --reload</small></div>`;
  }
}

document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('analyzeBtn').addEventListener('click', analyze);
  
  document.getElementById('prompt').addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') analyze();
  });
});

