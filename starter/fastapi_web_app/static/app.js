// Minimal browser JS: call the /health endpoint and show the result.
document.getElementById("ping").addEventListener("click", async () => {
  const out = document.getElementById("out");
  out.textContent = "…";
  try {
    const res = await fetch("/health");
    const data = await res.json();
    out.textContent = `Server says: ${data.status} (${data.app})`;
  } catch (e) {
    out.textContent = "Could not reach the server.";
  }
});
