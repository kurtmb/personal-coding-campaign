"use strict";

// ---------- State ----------
const S = {
  sessionId: null,
  scenarioId: null,
  scenario: null,
  active: false,        // is this a live, talkable session?
  busy: false,          // mid-request, ignore Send
  stream: null,         // persistent mic stream
  recorder: null,
  chunks: [],
};

// ---------- Elements ----------
const el = (id) => document.getElementById(id);
const chat = el("chat");
const sendBtn = el("send-btn");
const micDot = el("mic-dot");
const micText = el("mic-text");
const goalBanner = el("goal-banner");
const scenarioTitle = el("scenario-title");

// ---------- Init ----------
window.addEventListener("DOMContentLoaded", () => {
  loadScenarios();
  loadHistory();

  el("new-session-btn").addEventListener("click", () => {
    // "New conversation" just clears back to the scenario picker.
    resetToPicker();
  });
  sendBtn.addEventListener("click", stopAndSend);
  el("end-btn").addEventListener("click", endSession);
  el("restart-btn").addEventListener("click", () => {
    if (S.scenarioId) startSession(S.scenarioId);
  });
  el("summary-btn").addEventListener("click", showSummary);
  el("summary-close").addEventListener("click", () => el("summary-modal").classList.add("hidden"));
});

// ---------- Sidebar ----------
async function loadScenarios() {
  const { scenarios } = await (await fetch("/api/scenarios")).json();
  const list = el("scenario-list");
  list.innerHTML = "";
  scenarios.forEach((s) => {
    const item = document.createElement("div");
    item.className = "scenario-item";
    item.dataset.id = s.id;
    item.innerHTML = `<span class="emoji">${s.emoji}</span>
      <span class="meta">${s.title_en}<small>${s.title_ja}</small></span>`;
    item.addEventListener("click", () => startSession(s.id));
    list.appendChild(item);
  });
}

async function loadHistory() {
  const { sessions } = await (await fetch("/api/sessions")).json();
  const list = el("history-list");
  list.innerHTML = "";
  sessions.forEach((s) => {
    const item = document.createElement("div");
    item.className = "history-item";
    const when = new Date(s.created_at).toLocaleString();
    const badge = s.goal_reached ? '<span class="h-badge">✓ goal</span>' : "";
    item.innerHTML = `<span class="h-title">${s.title}</span>
      <span class="h-sub">${when} ${badge}</span>`;
    item.addEventListener("click", () => openPastSession(s.id));
    list.appendChild(item);
  });
}

function markActiveScenario(id) {
  document.querySelectorAll(".scenario-item").forEach((n) =>
    n.classList.toggle("active", n.dataset.id === id)
  );
}

// ---------- Session lifecycle ----------
function resetToPicker() {
  stopRecorder();
  S.sessionId = null;
  S.scenarioId = null;
  S.active = false;
  chat.innerHTML = `<div class="empty-state">
      <div class="empty-emoji">🍣</div>
      <p>Choose a scenario on the left and start speaking Japanese.</p>
      <p class="hint">The app will speak first — then your mic turns on automatically.
         Tap <b>Send</b> when you're done talking.</p></div>`;
  scenarioTitle.textContent = "Pick a scenario to begin";
  goalBanner.classList.add("hidden");
  goalBanner.classList.remove("reached");
  markActiveScenario(null);
  setControls({ end: false, restart: false, summary: false, send: false });
  setMic("idle");
}

async function startSession(scenarioId) {
  stopRecorder();
  chat.innerHTML = "";
  markActiveScenario(scenarioId);
  setMic("connecting");
  setControls({ end: false, restart: false, summary: false, send: false });

  const res = await fetch("/api/sessions", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ scenario_id: scenarioId }),
  });
  const data = await res.json();

  S.sessionId = data.session_id;
  S.scenarioId = scenarioId;
  S.scenario = data.scenario;
  S.active = true;

  scenarioTitle.textContent = `${data.scenario.emoji} ${data.scenario.title_en}`;
  goalBanner.textContent = `🎯 ${data.scenario.goal}`;
  goalBanner.classList.remove("hidden", "reached");
  setControls({ end: true, restart: true, summary: true, send: false });

  addBubble("ai", data.opening, { controls: true, revealed: false });
  loadHistory();

  await speak(data.opening.kanji);
  startRecording();
}

async function endSession() {
  if (!S.sessionId) return;
  stopRecorder();
  S.active = false;
  await fetch(`/api/sessions/${S.sessionId}/end`, { method: "POST" });
  setMic("idle");
  setControls({ end: false, restart: true, summary: true, send: false });
  loadHistory();
}

async function openPastSession(id) {
  stopRecorder();
  const data = await (await fetch(`/api/sessions/${id}`)).json();
  S.sessionId = id;
  S.scenarioId = data.session.scenario_id;
  S.active = false;
  chat.innerHTML = "";
  scenarioTitle.textContent = data.session.title + "  (past session)";
  goalBanner.textContent = data.session.goal_reached ? "✓ Goal reached" : "Goal not reached";
  goalBanner.classList.remove("hidden");
  goalBanner.classList.toggle("reached", !!data.session.goal_reached);
  markActiveScenario(null);

  data.messages.forEach((m) => {
    const isAi = m.role === "assistant";
    addBubble(isAi ? "ai" : "user", {
      kanji: m.kanji, hiragana: m.hiragana, english: m.english,
    }, isAi ? { controls: true, revealed: true } : {});
  });
  setControls({ end: false, restart: true, summary: true, send: false });
  setMic("idle");
}

// ---------- Rendering ----------
// opts: { controls: bool (Replay + Show text buttons), revealed: bool (start with text shown) }
function addBubble(who, line, opts = {}) {
  const { controls = false, revealed = true } = opts;
  const row = document.createElement("div");
  row.className = `msg ${who}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";

  let textHtml = `<div class="line-kanji">${escapeHtml(line.kanji || "")}</div>`;
  if (line.hiragana) textHtml += `<div class="line-hira">${escapeHtml(line.hiragana)}</div>`;
  if (line.english) textHtml += `<div class="line-en">${escapeHtml(line.english)}</div>`;

  if (controls) {
    const bar = document.createElement("div");
    bar.className = "ai-controls";

    const replay = document.createElement("button");
    replay.className = "chip";
    replay.textContent = "🔊 Replay";
    replay.addEventListener("click", () => speak(line.kanji));

    const toggle = document.createElement("button");
    toggle.className = "chip";

    const textEl = document.createElement("div");
    textEl.className = "ai-text";
    textEl.innerHTML = textHtml;

    const setRevealed = (show) => {
      textEl.classList.toggle("hidden", !show);
      toggle.textContent = show ? "🙈 Hide text" : "👁 Show text";
    };
    toggle.addEventListener("click", () => setRevealed(textEl.classList.contains("hidden")));

    bar.appendChild(replay);
    bar.appendChild(toggle);

    // Optional "how to respond" hint, revealed on demand so the scene stays voice-first.
    if (line.suggestion) {
      const hintBtn = document.createElement("button");
      hintBtn.className = "chip";
      const hintEl = document.createElement("div");
      hintEl.className = "ai-hint hidden";
      hintEl.innerHTML = "💡 " + escapeHtml(line.suggestion);
      const setHint = (show) => {
        hintEl.classList.toggle("hidden", !show);
        hintBtn.textContent = show ? "💡 Hide hint" : "💡 Hint";
      };
      hintBtn.addEventListener("click", () => setHint(hintEl.classList.contains("hidden")));
      setHint(false);
      bar.appendChild(hintBtn);
      bubble.appendChild(bar);
      bubble.appendChild(textEl);
      bubble.appendChild(hintEl);
    } else {
      bubble.appendChild(bar);
      bubble.appendChild(textEl);
    }
    setRevealed(revealed);
  } else {
    bubble.innerHTML = textHtml;
  }

  row.appendChild(bubble);
  chat.appendChild(row);
  chat.scrollTop = chat.scrollHeight;
  return row;
}

function addThinking() {
  const row = document.createElement("div");
  row.className = "msg ai";
  row.id = "thinking-row";
  row.innerHTML = `<div class="bubble"><div class="thinking"><span></span><span></span><span></span></div></div>`;
  chat.appendChild(row);
  chat.scrollTop = chat.scrollHeight;
}
function removeThinking() {
  const t = el("thinking-row");
  if (t) t.remove();
}

// ---------- Audio: TTS playback ----------
async function speak(text) {
  if (!text) return;
  setMic("speaking");
  try {
    const res = await fetch("/api/tts", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const audio = new Audio(url);
    await new Promise((resolve) => {
      audio.onended = resolve;
      audio.onerror = resolve;
      audio.play().catch(resolve);
    });
    URL.revokeObjectURL(url);
  } catch (e) {
    console.error("TTS failed", e);
  }
}

// ---------- Mic: walkie-talkie ----------
async function ensureStream() {
  if (S.stream) return S.stream;
  S.stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  return S.stream;
}

async function startRecording() {
  if (!S.active) return;
  try {
    await ensureStream();
  } catch (e) {
    setMic("idle");
    micText.textContent = "Mic blocked — allow microphone access";
    console.error(e);
    return;
  }
  S.chunks = [];
  const mime = MediaRecorder.isTypeSupported("audio/webm") ? "audio/webm" : "";
  S.recorder = new MediaRecorder(S.stream, mime ? { mimeType: mime } : undefined);
  S.recorder.ondataavailable = (e) => { if (e.data.size > 0) S.chunks.push(e.data); };
  S.recorder.onstop = onRecordingStopped;
  S.recorder.start();
  setMic("recording");
  setControls({ end: true, restart: true, summary: true, send: true });
}

function stopRecorder() {
  if (S.recorder && S.recorder.state === "recording") {
    S.recorder.onstop = null; // cancel without sending
    S.recorder.stop();
  }
  S.recorder = null;
}

function stopAndSend() {
  if (S.busy || !S.recorder || S.recorder.state !== "recording") return;
  S.busy = true;
  sendBtn.disabled = true;
  setMic("sending");
  S.recorder.stop(); // triggers onRecordingStopped
}

async function onRecordingStopped() {
  const blob = new Blob(S.chunks, { type: "audio/webm" });
  S.recorder = null;
  try {
    setMic("thinking");
    const fd = new FormData();
    fd.append("file", blob, "speech.webm");
    const stt = await (await fetch("/api/stt", { method: "POST", body: fd })).json();

    if (!stt.japanese) {
      // Nothing heard — go back to listening.
      S.busy = false;
      startRecording();
      return;
    }
    addBubble("user", { kanji: stt.japanese, english: stt.english });

    addThinking();
    const turn = await (await fetch(`/api/sessions/${S.sessionId}/turn`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: stt.japanese }),
    })).json();
    removeThinking();

    const r = turn.reply;
    addBubble("ai", { kanji: r.reply_kanji, hiragana: r.reply_hiragana, english: r.reply_english, suggestion: r.suggestion },
      { controls: true, revealed: false });

    if (r.goal_reached) {
      goalBanner.textContent = "✓ Goal reached! " + (r.goal_note || "");
      goalBanner.classList.add("reached");
    }

    await speak(r.reply_kanji);
    S.busy = false;
    startRecording();
  } catch (e) {
    console.error(e);
    removeThinking();
    S.busy = false;
    startRecording();
  }
}

// ---------- Summary ----------
async function showSummary() {
  if (!S.sessionId) return;
  const content = el("summary-content");
  content.innerHTML = '<div class="thinking"><span></span><span></span><span></span></div>';
  el("summary-modal").classList.remove("hidden");
  try {
    const data = await (await fetch(`/api/sessions/${S.sessionId}/summary`, { method: "POST" })).json();
    content.innerHTML = markdownToHtml(data.summary || "No summary available.");
  } catch (e) {
    content.textContent = "Could not generate feedback.";
  }
}

// ---------- Helpers ----------
function setControls({ end, restart, summary, send }) {
  el("end-btn").disabled = !end;
  el("restart-btn").disabled = !restart;
  el("summary-btn").disabled = !summary;
  sendBtn.disabled = !send;
}

function setMic(mode) {
  micDot.className = "mic-dot";
  const map = {
    idle: ["", "Idle"],
    connecting: ["thinking", "Starting…"],
    recording: ["recording", "Listening… tap Send when done"],
    sending: ["thinking", "Sending…"],
    thinking: ["thinking", "Thinking…"],
    speaking: ["speaking", "Speaking…"],
  };
  const [cls, text] = map[mode] || ["", "Idle"];
  if (cls) micDot.classList.add(cls);
  micText.textContent = text;
}

function escapeHtml(s) {
  return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Minimal Markdown renderer for the feedback summary.
function markdownToHtml(md) {
  const lines = md.split("\n");
  let html = "";
  let inList = false;
  const inline = (t) =>
    escapeHtml(t)
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/`(.+?)`/g, "<code>$1</code>");
  for (let raw of lines) {
    const line = raw.trimEnd();
    const h = line.match(/^(#{1,4})\s+(.*)/);
    const li = line.match(/^\s*[-*]\s+(.*)/);
    if (h) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<h3>${inline(h[2])}</h3>`;
    } else if (li) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += `<li>${inline(li[1])}</li>`;
    } else if (line === "") {
      if (inList) { html += "</ul>"; inList = false; }
    } else {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<p>${inline(line)}</p>`;
    }
  }
  if (inList) html += "</ul>";
  return html;
}
