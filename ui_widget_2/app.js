const tabDemo = document.getElementById("tab-demo");
const tabIndicator = document.getElementById("tab-indicator");
const statusBoard = document.getElementById("status-board");
const tabs = Array.from(document.querySelectorAll(".demo-tab"));
const cards = Array.from(document.querySelectorAll(".task-card"));

const summaryTitle = document.getElementById("summary-title");
const summaryTag = document.getElementById("summary-tag");
const summaryText = document.getElementById("summary-text");
const visibleCount = document.getElementById("visible-count");

const stateCopy = {
  all: {
    title: "全部",
    tag: "ALL",
    description: "展示所有任务条目，用来模拟控件处于总览状态时的拼接效果与内容联动。",
  },
  completed: {
    title: "已完成",
    tag: "COMPLETE",
    description: "保留已经完成的任务项，演示深色默认底板切换到选中态之后的稳定高亮表现。",
  },
  incomplete: {
    title: "未完成",
    tag: "INCOMPLETE",
    description: "只查看待处理内容，验证未完成筛选下的内容区、标签与选中状态是否同步变化。",
  },
  ongoing: {
    title: "进行中",
    tag: "ONGOING",
    description: "聚焦当前仍在推进的任务，观察红色高亮、悬停反馈和底部箭头一起联动的效果。",
  },
};

function updateIndicator(activeTab) {
  const railWrap = document.getElementById("tab-rail-wrap");
  const tabRect = activeTab.getBoundingClientRect();
  const railRect = railWrap.getBoundingClientRect();
  const center = tabRect.left - railRect.left + tabRect.width / 2;
  tabIndicator.style.left = `${center}px`;
}

function setActive(status) {
  const copy = stateCopy[status];
  let count = 0;
  let activeTab = tabs[0];

  tabs.forEach((tab) => {
    const isActive = tab.dataset.status === status;
    tab.classList.toggle("is-active", isActive);
    tab.setAttribute("aria-selected", String(isActive));

    if (isActive) {
      activeTab = tab;
      statusBoard.setAttribute("aria-labelledby", tab.id);
    }
  });

  cards.forEach((card) => {
    const matched = status === "all" || card.dataset.status === status;
    card.hidden = !matched;

    if (matched) {
      count += 1;
    }
  });

  summaryTitle.textContent = copy.title;
  summaryTag.textContent = copy.tag;
  summaryText.textContent = copy.description;
  visibleCount.textContent = String(count);

  updateIndicator(activeTab);
}

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    setActive(tab.dataset.status);
  });

  tab.addEventListener("keydown", (event) => {
    const currentIndex = tabs.indexOf(tab);
    let nextIndex = currentIndex;

    if (event.key === "ArrowRight") {
      nextIndex = (currentIndex + 1) % tabs.length;
    } else if (event.key === "ArrowLeft") {
      nextIndex = (currentIndex - 1 + tabs.length) % tabs.length;
    } else {
      return;
    }

    event.preventDefault();
    tabs[nextIndex].focus();
    setActive(tabs[nextIndex].dataset.status);
  });
});

window.addEventListener("resize", () => {
  const activeTab = document.querySelector(".demo-tab.is-active");
  if (activeTab) {
    updateIndicator(activeTab);
  }
});

setActive("all");
