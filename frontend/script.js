const API = "http://localhost:8000";

async function runReconciliation() {
  const res = await fetch(`${API}/reconcile`, { method: "POST" });
  const data = await res.json();
  renderTable(data.issues);
}

async function runAI() {
  const res = await fetch(`${API}/explain`, { method: "POST" });
  const data = await res.json();
  renderTable(data.issues);
}

async function resolveIssue(id) {
  await fetch(`${API}/resolve/${id}`, { method: "POST" });
  loadIssues();
}

async function loadIssues() {
  const res = await fetch(`${API}/issues`);
  const data = await res.json();
  renderTable(data.issues);
}

function getCategoryBadge(type) {
  switch (type) {
    case "AmountMismatch":
      return `<span class="badge orange">Amount Mismatch</span>`;
    case "MissingInInternalBook":
      return `<span class="badge red">Missing in Internal</span>`;
    case "MissingInCustodian":
      return `<span class="badge blue">Missing in Custodian</span>`;
    default:
      return `<span class="badge gray">${type}</span>`;
  }
}

function getSeverity(type) {
  if (type === "MissingInInternalBook")
    return `<span class="severity critical">Critical</span>`;
  if (type === "MissingInCustodian")
    return `<span class="severity high">High</span>`;
  return `<span class="severity medium">Medium</span>`;
}

function renderTable(issues) {
  const tbody = document.querySelector("#issuesTable tbody");
  tbody.innerHTML = "";

  issues.forEach(issue => {
    const row = document.createElement("tr");

    row.innerHTML = `
      <td>${issue.trade_id}</td>
      <td>${getCategoryBadge(issue.type)}</td>
      <td>${getSeverity(issue.type)}</td>
      <td>${issue.details}</td>
      <td>${issue.ai_cause || "-"}</td>
      <td>${issue.ai_action || "-"}</td>
      <td>${issue.status}</td>
      <td><button onclick="resolveIssue(${issue.trade_id})">Resolve</button></td>
    `;

    tbody.appendChild(row);
  });
}

loadIssues();
