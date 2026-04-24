const stage = document.querySelector(".stage");
const toast = document.querySelector(".toast");
const liveModal = document.querySelector(".live-modal");
const progressRail = document.querySelector(".progress-rail");
const progressValue = document.querySelector(".progress-value");
const resourceFlash = document.querySelector(".resource-flash");

let toastTimer = 0;
let progress = 72;

stage.dataset.area = "B";
stage.dataset.tab = "data";
stage.dataset.nav = "home";

function showToast(message) {
  window.clearTimeout(toastTimer);
  toast.textContent = message;
  toast.classList.add("is-visible");
  toastTimer = window.setTimeout(() => {
    toast.classList.remove("is-visible");
  }, 1500);
}

function pulseElement(element) {
  element.classList.remove("pulse");
  void element.offsetWidth;
  element.classList.add("pulse");
}

function setPressed(group, selector, activeElement) {
  group.querySelectorAll(selector).forEach((item) => {
    const selected = item === activeElement;
    item.classList.toggle("is-selected", selected);
    item.setAttribute("aria-pressed", String(selected));
    if (item.getAttribute("role") === "tab") {
      item.setAttribute("aria-selected", String(selected));
    }
  });
}

document.querySelectorAll(".switch-hit").forEach((button) => {
  button.addEventListener("click", () => {
    stage.dataset.area = button.dataset.area;
    setPressed(document, ".switch-hit", button);
    showToast(`区域 ${button.dataset.area} 已切换`);
  });
});

document.querySelectorAll(".tab-hit").forEach((button) => {
  button.addEventListener("click", () => {
    stage.dataset.tab = button.dataset.tab;
    setPressed(document, ".tab-hit", button);
    showToast(button.getAttribute("aria-label"));
  });
});

document.querySelectorAll(".option-hit").forEach((button) => {
  button.addEventListener("click", () => {
    if (button.dataset.radio) {
      button.classList.add("is-selected");
      button.setAttribute("aria-pressed", "true");
      showToast("单选项已保持选中");
      return;
    }

    const selected = !button.classList.contains("is-selected");
    button.classList.toggle("is-selected", selected);
    button.setAttribute("aria-pressed", String(selected));
    showToast(`${button.getAttribute("aria-label")} ${selected ? "开启" : "关闭"}`);
  });
});

document.querySelectorAll(".nav-hit").forEach((button) => {
  button.addEventListener("click", () => {
    stage.dataset.nav = button.dataset.nav;
    document.querySelectorAll(".nav-hit").forEach((item) => {
      const selected = item === button;
      item.classList.toggle("is-selected", selected);
      if (selected) {
        item.setAttribute("aria-current", "page");
      } else {
        item.removeAttribute("aria-current");
      }
    });
    showToast(button.getAttribute("aria-label"));
  });
});

document.querySelector(".main-card").addEventListener("click", (event) => {
  pulseElement(event.currentTarget);
  showToast("主菜单按钮已按下");
});

document.querySelector(".list-item").addEventListener("click", () => {
  liveModal.classList.add("is-open");
  liveModal.setAttribute("aria-hidden", "false");
  liveModal.querySelector(".danger").focus();
});

document.querySelectorAll("[data-live-close], [data-modal-action='cancel']").forEach((button) => {
  button.addEventListener("click", () => {
    liveModal.classList.remove("is-open");
    liveModal.setAttribute("aria-hidden", "true");
    showToast("操作已取消");
  });
});

document.querySelectorAll("[data-live-confirm], [data-modal-action='confirm']").forEach((button) => {
  button.addEventListener("click", () => {
    liveModal.classList.remove("is-open");
    liveModal.setAttribute("aria-hidden", "true");
    pulseElement(button);
    showToast("操作已确认");
  });
});

liveModal.addEventListener("click", (event) => {
  if (event.target === liveModal) {
    liveModal.classList.remove("is-open");
    liveModal.setAttribute("aria-hidden", "true");
  }
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && liveModal.classList.contains("is-open")) {
    liveModal.classList.remove("is-open");
    liveModal.setAttribute("aria-hidden", "true");
  }
});

function setProgress(nextValue) {
  progress = Math.max(0, Math.min(100, Math.round(nextValue)));
  const pos = `${(progress * 0.955).toFixed(2)}%`;
  progressRail.style.setProperty("--progress-pos", pos);
  progressRail.setAttribute("aria-valuenow", String(progress));
  progressValue.textContent = `${progress}%`;
}

function progressFromPointer(event) {
  const rect = progressRail.getBoundingClientRect();
  const ratio = (event.clientX - rect.left) / rect.width;
  setProgress(ratio * 100);
}

progressRail.addEventListener("pointerdown", (event) => {
  progressRail.setPointerCapture(event.pointerId);
  progressFromPointer(event);
});

progressRail.addEventListener("pointermove", (event) => {
  if (progressRail.hasPointerCapture(event.pointerId)) {
    progressFromPointer(event);
  }
});

progressRail.addEventListener("pointerup", (event) => {
  if (progressRail.hasPointerCapture(event.pointerId)) {
    progressRail.releasePointerCapture(event.pointerId);
    showToast(`进度 ${progress}%`);
  }
});

progressRail.addEventListener("keydown", (event) => {
  const step = event.shiftKey ? 10 : 1;
  if (event.key === "ArrowLeft" || event.key === "ArrowDown") {
    event.preventDefault();
    setProgress(progress - step);
  }
  if (event.key === "ArrowRight" || event.key === "ArrowUp") {
    event.preventDefault();
    setProgress(progress + step);
  }
  if (event.key === "Home") {
    event.preventDefault();
    setProgress(0);
  }
  if (event.key === "End") {
    event.preventDefault();
    setProgress(100);
  }
});

document.querySelectorAll(".resource-hit").forEach((button) => {
  button.addEventListener("click", () => {
    const rect = button.getBoundingClientRect();
    const stageRect = stage.getBoundingClientRect();
    const left = ((rect.right - 48 - stageRect.left) / stageRect.width) * 100;
    const top = ((rect.top + 13 - stageRect.top) / stageRect.height) * 100;
    resourceFlash.style.left = `${left}%`;
    resourceFlash.style.top = `${top}%`;
    resourceFlash.classList.remove("is-live");
    void resourceFlash.offsetWidth;
    resourceFlash.classList.add("is-live");
    showToast(`${button.getAttribute("aria-label")} +1`);
  });
});

document.querySelectorAll(".avatar-hit, .level-hit").forEach((button) => {
  button.addEventListener("click", () => {
    pulseElement(button);
    showToast(button.getAttribute("aria-label"));
  });
});

setProgress(progress);
