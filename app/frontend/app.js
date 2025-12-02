const API_BASE = "/api";

document.getElementById("orderForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    ownerShortname: document.getElementById("ownerShortname").value,
    institute: document.getElementById("institute").value,
    purpose: document.getElementById("purpose").value,
    costCenter: document.getElementById("costCenter").value
  };

  try {
    const response = await fetch(`${API_BASE}/start_process`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await response.json();
    
    if (response.ok) {
      alert("Process started: " + data.processInstanceId);
      document.getElementById("orderForm").reset();
    } else {
      alert("Error: " + (data.error || "Unknown error"));
    }
  } catch (error) {
    alert("Error: " + error.message);
  }
});

async function loadApprovals() {
  try {
    const response = await fetch(`${API_BASE}/get_pending_approvals`);
    const tasks = await response.json();

    const list = document.getElementById("approvalsList");
    
    if (tasks.length === 0) {
      list.innerHTML = "<p>No pending approvals</p>";
      return;
    }

    list.innerHTML = tasks.map(task => `
      <div class="task">
        <strong>${task.name}</strong><br>
        Process ID: ${task.processInstanceId}<br>
        <button class="approve" onclick="approveTask('${task.id}', true)">Approve</button>
        <button class="reject" onclick="approveTask('${task.id}', false)">Reject</button>
      </div>
    `).join("");
  } catch (error) {
    alert("Error loading approvals: " + error.message);
  }
}

async function approveTask(taskId, approved) {
  try {
    const response = await fetch(`${API_BASE}/approve_task`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ taskId, approved })
    });

    const data = await response.json();
    
    if (response.ok) {
      alert("Task " + (approved ? "approved" : "rejected"));
      loadApprovals();
    } else {
      alert("Error: " + (data.error || "Unknown error"));
    }
  } catch (error) {
    alert("Error: " + error.message);
  }
}

window.onload = loadApprovals;
