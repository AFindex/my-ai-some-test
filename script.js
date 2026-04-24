const presets = {
  mission: {
    accent: "#e90000",
    accent2: "#ff2828",
    accent3: "#9a0000",
    shade1: "#7f0000",
    shade2: "#bd0000",
    plate: "#171a1a",
    labelNumber: "#e5e6e6",
    stripe: "#333536",
    label: "MISSION PROGRESS",
    value: 75,
  },
  data: {
    accent: "#ffc400",
    accent2: "#ffd84b",
    accent3: "#d89200",
    shade1: "#c98300",
    shade2: "#f2b900",
    plate: "#221f07",
    labelNumber: "#ffc400",
    stripe: "#9a9da0",
    label: "DATA COLLECTION",
    value: 45,
  },
  signal: {
    accent: "#10b8c7",
    accent2: "#72f2ff",
    accent3: "#08717b",
    shade1: "#006170",
    shade2: "#00a6b8",
    plate: "#121819",
    labelNumber: "#dffcff",
    stripe: "#7a9094",
    label: "SIGNAL SYNC",
    value: 62,
  },
  mono: {
    accent: "#cfd0d1",
    accent2: "#ffffff",
    accent3: "#767a7d",
    shade1: "#5a5e61",
    shade2: "#a8abad",
    plate: "#141617",
    labelNumber: "#f0f0f0",
    stripe: "#9a9a9a",
    label: "SYSTEM LOAD",
    value: 88,
  },
};

const state = {
  preset: "mission",
  progress: 75,
  playing: false,
  raf: 0,
  direction: 1,
};

const root = document.documentElement;
const progressRange = document.querySelector("#progressRange");
const progressNumber = document.querySelector("#progressNumber");
const labelInput = document.querySelector("#labelInput");
const readoutValue = document.querySelector("#readoutValue");
const percentText = document.querySelector("#percentText");
const kickerText = document.querySelector("#kickerText");
const fillClipRect = document.querySelector("#fillClipRect");
const pulseButton = document.querySelector("#pulseButton");
const stackSvg = document.querySelector("#stackSvg");
const explodeButton = document.querySelector("#explodeButton");
const stripePattern = document.querySelector("#stripePattern");
const fillStops = [
  document.querySelector(".fill-stop-1"),
  document.querySelector(".fill-stop-2"),
  document.querySelector(".fill-stop-3"),
  document.querySelector(".fill-stop-4"),
];
const shadeStops = [
  document.querySelector(".shade-stop-1"),
  document.querySelector(".shade-stop-2"),
];

function clampProgress(value) {
  const number = Number(value);
  if (Number.isNaN(number)) {
    return 0;
  }
  return Math.max(0, Math.min(100, Math.round(number)));
}

function setCssVar(name, value) {
  root.style.setProperty(name, value);
}

function applyPreset(name) {
  const preset = presets[name];
  state.preset = name;

  setCssVar("--accent", preset.accent);
  setCssVar("--accent-2", preset.accent2);
  setCssVar("--accent-3", preset.accent3);
  setCssVar("--plate-color", preset.plate);
  setCssVar("--label-number", preset.labelNumber);
  setCssVar("--stripe-color", preset.stripe);

  fillStops[0].setAttribute("stop-color", preset.accent3);
  fillStops[1].setAttribute("stop-color", preset.accent);
  fillStops[2].setAttribute("stop-color", preset.accent2);
  fillStops[3].setAttribute("stop-color", preset.accent);
  shadeStops[0].setAttribute("stop-color", preset.shade1);
  shadeStops[1].setAttribute("stop-color", preset.shade2);

  labelInput.value = preset.label;
  kickerText.textContent = preset.label;
  setProgress(preset.value);

  document.querySelectorAll(".preset-button").forEach((button) => {
    button.classList.toggle("is-active", button.dataset.preset === name);
  });
}

function setProgress(value) {
  state.progress = clampProgress(value);
  const maxWidth = 650;
  const minWidth = state.progress === 0 ? 0 : 36;
  const width = minWidth + (maxWidth - minWidth) * (state.progress / 100);

  fillClipRect.setAttribute("width", width.toFixed(1));
  progressRange.value = state.progress;
  progressNumber.value = state.progress;
  readoutValue.textContent = state.progress;
  percentText.textContent = state.progress;

  document.querySelectorAll("[data-jump]").forEach((button) => {
    button.classList.toggle("is-active", Number(button.dataset.jump) === state.progress);
  });
}

function syncLabel() {
  const label = labelInput.value.trim() || presets[state.preset].label;
  kickerText.textContent = label.toUpperCase();
}

function tick() {
  const next = state.progress + state.direction;
  if (next >= 100 || next <= 0) {
    state.direction *= -1;
  }
  setProgress(next);
  state.raf = window.requestAnimationFrame(tick);
}

function setPlaying(playing) {
  state.playing = playing;
  pulseButton.classList.toggle("is-playing", playing);
  pulseButton.querySelector("span").textContent = playing ? "暂停" : "播放";
  pulseButton.setAttribute("title", playing ? "暂停动画" : "播放动画");

  if (playing) {
    window.cancelAnimationFrame(state.raf);
    state.raf = window.requestAnimationFrame(tick);
  } else {
    window.cancelAnimationFrame(state.raf);
  }
}

document.querySelectorAll(".preset-button").forEach((button) => {
  button.addEventListener("click", () => applyPreset(button.dataset.preset));
});

progressRange.addEventListener("input", () => {
  setPlaying(false);
  setProgress(progressRange.value);
});

progressNumber.addEventListener("input", () => {
  setPlaying(false);
  setProgress(progressNumber.value);
});

labelInput.addEventListener("input", syncLabel);

document.querySelectorAll("[data-jump]").forEach((button) => {
  button.addEventListener("click", () => {
    setPlaying(false);
    setProgress(button.dataset.jump);
  });
});

pulseButton.addEventListener("click", () => setPlaying(!state.playing));

document.querySelector("#randomButton").addEventListener("click", () => {
  setPlaying(false);
  const names = Object.keys(presets);
  const nextPreset = names[Math.floor(Math.random() * names.length)];
  applyPreset(nextPreset);
  setProgress(Math.floor(Math.random() * 101));
});

document.querySelectorAll("[data-layer]").forEach((checkbox) => {
  checkbox.addEventListener("change", () => {
    const layer = document.querySelector(`#${checkbox.dataset.layer}`);
    layer.classList.toggle("is-hidden", !checkbox.checked);
  });
});

explodeButton.addEventListener("click", () => {
  const exploded = !stackSvg.classList.contains("is-exploded");
  stackSvg.classList.toggle("is-exploded", exploded);
  explodeButton.textContent = exploded ? "合成" : "拆分";
});

document.querySelectorAll(".density-button").forEach((button) => {
  button.addEventListener("click", () => {
    const density = Number(button.dataset.density);
    stripePattern.setAttribute("width", density);
    stripePattern.setAttribute("height", density);
    document.querySelectorAll(".density-button").forEach((item) => {
      item.classList.toggle("is-active", item === button);
    });
  });
});

applyPreset("mission");
