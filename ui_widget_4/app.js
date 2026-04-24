const stage = document.getElementById("uiStage");

const toast = {
  group: document.getElementById("toastGroup"),
  title: document.getElementById("toastTitle"),
  subtitle: document.getElementById("toastSubtitle"),
  timer: null,
};

const resourceState = {
  permit: { value: 1280, step: 1, label: "作战许可", en: "PERMIT UPDATED" },
  orundum: { value: 3650, step: 120, label: "合成玉", en: "ORUNDUM UPDATED" },
  credit: { value: 24890, step: 500, label: "信用点", en: "CREDIT UPDATED" },
};

let sliderValue = 48;
let progressValue = 72;
let progressTimer = null;
let draggingSlider = false;
let sliderCaptureTarget = null;

const messages = {
  confirm: ["作战许可已确认", "// OPERATION CONFIRMED"],
  "close-panel": ["控制面板已关闭", "// PANEL CLOSED"],
  cancel: ["行动已取消", "// ACTION CANCELED"],
  start: ["行动开始执行", "// ACTION STARTED"],
  details: ["详细信息已展开", "// DETAILS OPENED"],
};

function showToast(title, subtitle) {
  window.clearTimeout(toast.timer);
  toast.title.textContent = title;
  toast.subtitle.textContent = subtitle;
  toast.group.classList.add("is-visible");
  toastClose.setAttribute("tabindex", "0");
  toast.timer = window.setTimeout(() => {
    toast.group.classList.remove("is-visible");
    toastClose.setAttribute("tabindex", "-1");
  }, 2600);
}

function pressFeedback(element) {
  element.classList.add("is-pressed");
  window.setTimeout(() => element.classList.remove("is-pressed"), 150);
}

function activateWithKeyboard(element, handler) {
  element.addEventListener("keydown", (event) => {
    if (event.key !== "Enter" && event.key !== " ") return;
    event.preventDefault();
    handler(event);
  });
}

document.querySelectorAll(".command-zone").forEach((zone) => {
  const action = zone.dataset.action;
  const handler = () => {
    pressFeedback(zone);

    if (action === "start") runProgress();
    if (action === "cancel") setProgress(0);

    const [title, subtitle] = messages[action] || ["指令已执行", "// COMMAND EXECUTED"];
    showToast(title, subtitle);
  };

  zone.addEventListener("click", handler);
  activateWithKeyboard(zone, handler);
});

document.querySelectorAll(".nav-zone").forEach((zone) => {
  const handler = () => {
    pressFeedback(zone);
    document.querySelectorAll(".nav-zone").forEach((item) => item.classList.remove("is-selected"));
    zone.classList.add("is-selected");

    const label = zone.getAttribute("aria-label");
    showToast(`${label}模块已激活`, `// ${zone.dataset.nav.toUpperCase()} ACTIVE`);
  };

  zone.addEventListener("click", handler);
  activateWithKeyboard(zone, handler);
});

document.querySelectorAll(".list-row").forEach((row) => {
  const handler = () => {
    pressFeedback(row);
    document.querySelectorAll(".list-row").forEach((item) => item.classList.remove("is-selected"));
    row.classList.add("is-selected");
    showToast(`物流单元 ${row.dataset.row} 已选中`, "// LOGISTICS UNIT SELECTED");
  };

  row.addEventListener("click", handler);
  activateWithKeyboard(row, handler);
});

document.querySelector(".card-zone").addEventListener("click", (event) => {
  pressFeedback(event.currentTarget);
  showToast(messages.details[0], messages.details[1]);
});

activateWithKeyboard(document.querySelector(".card-zone"), (event) => {
  pressFeedback(event.currentTarget);
  showToast(messages.details[0], messages.details[1]);
});

document.querySelectorAll(".resource-plus").forEach((button) => {
  const handler = () => {
    pressFeedback(button);
    const key = button.dataset.resourceTarget;
    const state = resourceState[key];
    state.value += state.step;
    const group = document.querySelector(`.resource-live[data-resource="${key}"]`);
    group.querySelector(".live-value").textContent = String(state.value);
    group.classList.add("is-bumped");
    window.setTimeout(() => group.classList.remove("is-bumped"), 220);
    showToast(`${state.label} +${state.step}`, `// ${state.en}`);
  };

  button.addEventListener("click", handler);
  activateWithKeyboard(button, handler);
});

function setSlider(value) {
  sliderValue = Math.max(0, Math.min(100, Math.round(value)));
  const fill = document.getElementById("sliderFill");
  const handle = document.getElementById("sliderHandle");
  const trackX = 992;
  const trackWidth = 244;
  const fillWidth = (trackWidth * sliderValue) / 100;
  const handleX = trackX + fillWidth - 12.5;

  fill.setAttribute("width", Math.max(2, fillWidth - 2).toFixed(2));
  handle.setAttribute("x", handleX.toFixed(2));
  handle.setAttribute("aria-valuenow", String(sliderValue));
}

function sliderValueFromPointer(event) {
  const point = stage.createSVGPoint();
  point.x = event.clientX;
  point.y = event.clientY;
  const svgPoint = point.matrixTransform(stage.getScreenCTM().inverse());
  return ((svgPoint.x - 992) / 244) * 100;
}

document.querySelectorAll("[data-slider-step]").forEach((button) => {
  const handler = () => {
    pressFeedback(button);
    setSlider(sliderValue + Number(button.dataset.sliderStep));
    showToast(`滑块值 ${sliderValue}%`, "// SLIDER ADJUSTED");
  };

  button.addEventListener("click", handler);
  activateWithKeyboard(button, handler);
});

const dragZone = document.getElementById("sliderDragZone");
const sliderHandle = document.getElementById("sliderHandle");
const sliderControl = document.getElementById("sliderControl");

function beginSliderDrag(event) {
  draggingSlider = true;
  sliderControl.classList.add("is-dragging");
  setSlider(sliderValueFromPointer(event));
  sliderCaptureTarget = event.currentTarget;
  try {
    sliderCaptureTarget.setPointerCapture?.(event.pointerId);
  } catch {
    sliderCaptureTarget = null;
  }
}

function moveSliderDrag(event) {
  if (!draggingSlider) return;
  setSlider(sliderValueFromPointer(event));
}

function endSliderDrag(event) {
  if (!draggingSlider) return;
  draggingSlider = false;
  sliderControl.classList.remove("is-dragging");
  try {
    sliderCaptureTarget?.releasePointerCapture?.(event.pointerId);
  } catch {
    // Pointer capture can be released automatically when the pointer leaves the SVG.
  }
  sliderCaptureTarget = null;
  showToast(`滑块值 ${sliderValue}%`, "// SLIDER SET");
}

dragZone.addEventListener("pointerdown", beginSliderDrag);
sliderHandle.addEventListener("pointerdown", beginSliderDrag);
stage.addEventListener("pointermove", moveSliderDrag);
stage.addEventListener("pointerup", endSliderDrag);
stage.addEventListener("pointercancel", endSliderDrag);

sliderHandle.addEventListener("keydown", (event) => {
  if (event.key === "ArrowLeft" || event.key === "ArrowDown") {
    event.preventDefault();
    setSlider(sliderValue - 5);
  }
  if (event.key === "ArrowRight" || event.key === "ArrowUp") {
    event.preventDefault();
    setSlider(sliderValue + 5);
  }
});

const switchControl = document.getElementById("switchControl");
function toggleSwitch() {
  pressFeedback(switchControl);
  const next = !switchControl.classList.contains("is-on");
  switchControl.classList.toggle("is-on", next);
  switchControl.setAttribute("aria-checked", String(next));
  showToast(next ? "开关已开启" : "开关已关闭", next ? "// SWITCH ON" : "// SWITCH OFF");
}

switchControl.addEventListener("click", toggleSwitch);
activateWithKeyboard(switchControl, toggleSwitch);

function setProgress(value) {
  progressValue = Math.max(0, Math.min(100, Math.round(value)));
  const progressText = document.getElementById("progressValue");
  const progressFill = document.getElementById("progressFill");
  const start = 93;
  const width = 354;
  const fillEnd = start + (width * progressValue) / 100;
  const notch = Math.max(start, fillEnd - 33);

  progressText.textContent = `${progressValue}%`;
  progressFill.setAttribute("d", `M93 793 H${fillEnd.toFixed(1)} L${notch.toFixed(1)} 802 H93 Z`);
}

function runProgress() {
  window.clearInterval(progressTimer);
  if (progressValue >= 100) setProgress(0);
  progressTimer = window.setInterval(() => {
    setProgress(progressValue + 4);
    if (progressValue >= 100) {
      window.clearInterval(progressTimer);
      showToast("数据传输完成", "// DATA TRANSFER COMPLETE");
    }
  }, 120);
}

const progressControl = document.getElementById("progressControl");
progressControl.addEventListener("click", () => {
  pressFeedback(progressControl);
  runProgress();
});
activateWithKeyboard(progressControl, () => {
  pressFeedback(progressControl);
  runProgress();
});

document.querySelectorAll(".tab").forEach((tab) => {
  const handler = () => {
    pressFeedback(tab);
    document.querySelectorAll(".tab").forEach((item) => {
      item.classList.remove("is-selected");
      item.setAttribute("aria-selected", "false");
    });
    tab.classList.add("is-selected");
    tab.setAttribute("aria-selected", "true");
    showToast(`${tab.getAttribute("aria-label")}页已切换`, `// ${tab.dataset.tab.toUpperCase()} TAB`);
  };

  tab.addEventListener("click", handler);
  activateWithKeyboard(tab, handler);
});

const toastClose = document.getElementById("toastClose");
const closeToast = () => {
  pressFeedback(toastClose);
  window.clearTimeout(toast.timer);
  toast.group.classList.remove("is-visible");
  toastClose.setAttribute("tabindex", "-1");
};

toastClose.addEventListener("click", closeToast);
activateWithKeyboard(toastClose, closeToast);

setSlider(sliderValue);
setProgress(progressValue);
