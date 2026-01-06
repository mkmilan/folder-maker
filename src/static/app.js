const form = document.getElementById("builderForm");
const statusEl = document.getElementById("status");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  statusEl.textContent = "";
  statusEl.classList.remove("error", "success");

  const data = Object.fromEntries(new FormData(form).entries());
  data.bsCount = Number(data.bsCount);

  try {
    const response = await fetch("/create", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const result = await response.json();
    if (!result.ok) {
      throw new Error(result.error || "Request failed.");
    }
    statusEl.textContent = `Created folders under: ${result.root}`;
    statusEl.classList.add("success");
  } catch (error) {
    statusEl.textContent = error.message;
    statusEl.classList.add("error");
  }
});
