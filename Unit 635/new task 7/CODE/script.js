// Offline Notes
// 7.1 Save locally using localStorage
// 7.2 Retrieve locally using localStorage
// 7.3 Offline support using a Service Worker (caches the app files)

const KEY = "offline_note_v1";

const note = document.getElementById("note");
const message = document.getElementById("message");
const netStatus = document.getElementById("netStatus");

document.getElementById("saveBtn").addEventListener("click", saveNote);
document.getElementById("loadBtn").addEventListener("click", loadNote);
document.getElementById("clearBtn").addEventListener("click", clearNote);

// Auto load note on startup (7.2)
loadNote();

// Network indicator for evidence (helps show online/offline state)
updateNetworkStatus();
window.addEventListener("online", updateNetworkStatus);
window.addEventListener("offline", updateNetworkStatus);

function saveNote(){
  const text = note.value.trim();

  // 7.1 Save data locally
  localStorage.setItem(KEY, text);

  console.log("Saved to localStorage:", text);
  message.textContent = text ? "Saved locally." : "Saved an empty note.";
}

function loadNote(){
  // 7.2 Retrieve data locally
  const saved = localStorage.getItem(KEY) || "";
  note.value = saved;

  console.log("Loaded from localStorage:", saved);
  message.textContent = saved ? "Loaded saved note." : "No saved note found.";
}

function clearNote(){
  localStorage.removeItem(KEY);
  note.value = "";
  console.log("Cleared localStorage key:", KEY);
  message.textContent = "Cleared.";
}

function updateNetworkStatus(){
  const online = navigator.onLine;
  netStatus.textContent = online ? "Online" : "Offline";
}

// 7.3 Offline support: register a service worker
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("./sw.js")
    .then(() => console.log("Service Worker registered"))
    .catch((err) => console.error("Service Worker error:", err));
}
