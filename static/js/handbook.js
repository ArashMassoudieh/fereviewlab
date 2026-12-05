// FE Reference Handbook side panel. The student picks their own copy of the NCEES PDF;
// it is stored in this browser with IndexedDB and shown in the browser's PDF viewer.
// Nothing is sent to the server.
(function () {
  "use strict";

  const panel = document.getElementById("handbook");
  if (!panel || !window.indexedDB) return;
  const el = (id) => document.getElementById(id);
  const toggles = [...document.querySelectorAll("[data-handbook-toggle]")];
  const frame = el("handbook-frame");
  const setup = el("handbook-setup");
  const input = el("handbook-input");
  const error = el("handbook-error");
  const fileLabel = el("handbook-file");
  const newTab = el("handbook-newtab");
  const replaceBtn = el("handbook-replace");
  const removeBtn = el("handbook-remove");
  const KEY = "handbook";
  const WIDTH_KEY = "fereview-handbook-width";
  const OPEN_KEY = "fereview-handbook-open";
  let url = null;

  // ---------- Storage ----------
  function db() {
    return new Promise((resolve, reject) => {
      const req = indexedDB.open("fereview-handbook", 1);
      req.onupgradeneeded = () => req.result.createObjectStore("files");
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error);
    });
  }
  async function run(mode, fn) {
    const conn = await db();
    return new Promise((resolve, reject) => {
      const tx = conn.transaction("files", mode);
      const req = fn(tx.objectStore("files"));
      tx.oncomplete = () => { conn.close(); resolve(req && req.result); };
      tx.onerror = tx.onabort = () => { conn.close(); reject(tx.error); };
    });
  }
  const load = () => run("readonly", (s) => s.get(KEY));
  const save = (record) => run("readwrite", (s) => s.put(record, KEY));
  const forget = () => run("readwrite", (s) => s.delete(KEY));

  // ---------- Display ----------
  function show(record) {
    if (url) URL.revokeObjectURL(url);
    url = record ? URL.createObjectURL(new Blob([record.blob], { type: "application/pdf" })) : null;
    frame.hidden = !record;
    setup.hidden = !!record;
    replaceBtn.hidden = removeBtn.hidden = newTab.hidden = !record;
    fileLabel.textContent = record ? record.name : "";
    if (record) {
      frame.src = url;
      newTab.href = url;
    } else {
      frame.removeAttribute("src");
    }
  }

  async function choose(file) {
    error.textContent = "";
    if (!file) return;
    const head = new Uint8Array(await file.slice(0, 5).arrayBuffer());
    if (String.fromCharCode(...head) !== "%PDF-") {
      error.textContent = "That file isn't a PDF. Choose the handbook PDF you downloaded from NCEES.";
      return;
    }
    const record = { blob: file, name: file.name, size: file.size, saved: Date.now() };
    try {
      await save(record);
    } catch (e) {
      error.textContent = "This browser wouldn't store the file (it may be in private mode or out of space). It will show until you leave this page.";
    }
    show(record);
  }

  // ---------- Open, close, resize ----------
  function setOpen(open) {
    panel.hidden = !open;
    document.body.classList.toggle("handbook-open", open);
    toggles.forEach((b) => b.setAttribute("aria-expanded", String(open)));
    try { localStorage.setItem(OPEN_KEY, open ? "1" : "0"); } catch (e) { /* storage off */ }
  }

  function setWidth(px) {
    const w = Math.round(Math.min(Math.max(px, 320), window.innerWidth - 360));
    document.documentElement.style.setProperty("--handbook-width", w + "px");
    return w;
  }

  const resize = el("handbook-resize");
  resize.addEventListener("pointerdown", (e) => {
    e.preventDefault();
    resize.setPointerCapture(e.pointerId);
    document.body.classList.add("handbook-resizing");   // stops the PDF frame from eating pointer events
    const move = (ev) => setWidth(window.innerWidth - ev.clientX);
    const up = (ev) => {
      resize.removeEventListener("pointermove", move);
      resize.removeEventListener("pointerup", up);
      document.body.classList.remove("handbook-resizing");
      try { localStorage.setItem(WIDTH_KEY, String(setWidth(window.innerWidth - ev.clientX))); } catch (e2) { /* storage off */ }
    };
    resize.addEventListener("pointermove", move);
    resize.addEventListener("pointerup", up);
  });

  toggles.forEach((b) => b.addEventListener("click", () => setOpen(panel.hidden)));
  el("handbook-close").addEventListener("click", () => setOpen(false));
  input.addEventListener("change", () => { choose(input.files[0]); input.value = ""; });
  replaceBtn.addEventListener("click", () => input.click());
  removeBtn.addEventListener("click", async () => {
    if (!confirm("Remove the handbook from this browser? You can choose it again any time.")) return;
    try { await forget(); } catch (e) { /* nothing stored */ }
    show(null);
  });

  try {
    const w = Number(localStorage.getItem(WIDTH_KEY));
    if (w) setWidth(w);
    if (localStorage.getItem(OPEN_KEY) === "1" && window.innerWidth >= 900) setOpen(true);
  } catch (e) { /* storage off */ }
  load().then((record) => show(record || null)).catch(() => show(null));
})();
