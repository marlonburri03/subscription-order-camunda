document.getElementById("orderForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    ownerShortname: document.getElementById("ownerShortname").value,
    institute: document.getElementById("institute").value,
    purpose: document.getElementById("purpose").value,
    costCenter: document.getElementById("costCenter").value
  };

  const response = await fetch(
    "https://<your-static-web-app>.azurewebsites.net/api/start_process",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    }
  );

  const data = await response.json();
  alert("Process gestartet: " + data.processInstanceId);
});
