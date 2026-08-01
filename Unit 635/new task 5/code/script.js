// Mini JS: only toggles classes (CSS does the styling + effects)

const root = document.documentElement;
const toast = document.getElementById("toast");
const modal = document.getElementById("modal");

document.getElementById("themeBtn").addEventListener("click", () => {
  const light = root.getAttribute("data-theme") === "light";
  root.setAttribute("data-theme", light ? "dark" : "light");
});

document.getElementById("toastBtn").addEventListener("click", () => showToast("Saved. Keep going."));

document.getElementById("openModal").addEventListener("click", () => {
  modal.classList.add("open");
  modal.setAttribute("aria-hidden", "false");
  document.getElementById("taskName").focus();
});

modal.addEventListener("click", (e) => {
  if (e.target.matches("[data-close]")) closeModal();
});

document.getElementById("saveBtn").addEventListener("click", () => {
  const name = document.getElementById("taskName").value.trim();
  if (!name) return showToast("Type a task name first.");
  const count = document.getElementById("count");
  count.textContent = String((Number(count.textContent) || 0) + 1);
  document.getElementById("taskName").value = "";
  closeModal();
  showToast("Task added.");
});

document.querySelectorAll("button[data-done]").forEach(btn => {
  btn.addEventListener("click", () => showToast("Marked as done."));
});

document.querySelectorAll("button[data-jump]").forEach(btn => {
  btn.addEventListener("click", () => {
    const target = btn.getAttribute("data-jump");
    document.querySelector(target)?.scrollIntoView({ behavior: "smooth" });
  });
});

function closeModal(){
  modal.classList.remove("open");
  modal.setAttribute("aria-hidden", "true");
}

function showToast(msg){
  toast.textContent = msg;
  toast.classList.remove("show");
  void toast.offsetWidth; // restart animation
  toast.classList.add("show");
}
