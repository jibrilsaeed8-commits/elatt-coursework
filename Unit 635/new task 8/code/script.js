// Adaptive Dashboard
// 8.1 Device capabilities: screen size, pointer type, orientation
// 8.3 Dynamic adaptation: menu button toggles nav on mobile

const deviceTag = document.getElementById("deviceTag");
const screenPill = document.getElementById("screenPill");
const pointerPill = document.getElementById("pointerPill");
const orientationPill = document.getElementById("orientationPill");

const menuBtn = document.getElementById("menuBtn");
const nav = document.getElementById("nav");

menuBtn.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  menuBtn.setAttribute("aria-expanded", String(open));
});

updateDeviceInfo();
window.addEventListener("resize", updateDeviceInfo);
window.addEventListener("orientationchange", updateDeviceInfo);

function updateDeviceInfo(){
  const w = window.innerWidth;
  const h = window.innerHeight;

  screenPill.textContent = `Screen: ${w} × ${h}`;

  // Pointer capability (mouse vs touch)
  const coarse = window.matchMedia("(pointer: coarse)").matches;
  pointerPill.textContent = coarse ? "Pointer: Touch (coarse)" : "Pointer: Mouse/Trackpad (fine)";

  // Orientation
  const portrait = window.matchMedia("(orientation: portrait)").matches;
  orientationPill.textContent = portrait ? "Orientation: Portrait" : "Orientation: Landscape";

  // Simple form factor label for evidence (8.2)
  let form = "Desktop";
  if (w <= 640) form = "Mobile";
  else if (w <= 900) form = "Tablet";

  deviceTag.textContent = `${form} layout active`;

  console.log("Device info:", { w, h, coarse, portrait, form });
}
