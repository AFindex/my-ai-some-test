const board = document.getElementById('board');
const stateText = document.getElementById('stateText');
let progress = 68;
let rating = 4;
let tab = 0;
let switchOn = true;

loadSvg();

async function loadSvg() {
  try {
    const response = await fetch('redraw.svg', { cache: 'no-store' });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    board.innerHTML = await response.text();
  } catch (error) {
    const fallback = document.createElement('object');
    fallback.type = 'image/svg+xml';
    fallback.data = 'redraw.svg';
    fallback.style.width = '100%';
    fallback.style.height = '100%';
    board.replaceChildren(fallback);
    stateText.textContent = `SVG 用 object 回退加载：${error.message}`;
    return;
  }
  wire();
  renderState();
}

function q(selector) {
  return board.querySelector(selector);
}

function qa(selector) {
  return [...board.querySelectorAll(selector)];
}

function setText() {
  stateText.textContent = `tab=${tab + 1} progress=${progress}% rating=${rating} switch=${switchOn ? 'ON' : 'OFF'}`;
}

function interactive(element, onClick) {
  if (!element) return;
  element.addEventListener('pointerenter', () => element.classList.add('interactive-hover'));
  element.addEventListener('pointerleave', () => element.classList.remove('interactive-hover', 'interactive-press'));
  element.addEventListener('pointerdown', () => element.classList.add('interactive-press'));
  element.addEventListener('pointerup', () => {
    element.classList.remove('interactive-press');
    onClick?.(element);
  });
}

function wire() {
  qa('.ui-button,.secondary,.resource,.listitem').forEach((element) =>
    interactive(element, () => {
      qa('.selected').forEach((selected) => selected.classList.remove('selected'));
      element.classList.add('selected');
    })
  );
  interactive(q('#switches'), () => {
    switchOn = !switchOn;
    renderState();
  });
  interactive(q('#toast'), () => showToast());
  qa('#rating use').forEach((element, index) =>
    interactive(element, () => {
      rating = index + 1;
      renderState();
    })
  );
  interactive(q('#tabs'), () => {
    tab = (tab + 1) % 5;
    renderState();
  });
  document.querySelectorAll('[data-progress]').forEach((button) => {
    button.onclick = () => {
      progress = Math.max(0, Math.min(100, progress + Number(button.dataset.progress)));
      renderState();
    };
  });
  document.getElementById('toastBtn').onclick = showToast;
  board.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowRight') {
      progress = Math.min(100, progress + 5);
      renderState();
    }
    if (event.key === 'ArrowLeft') {
      progress = Math.max(0, progress - 5);
      renderState();
    }
    if (event.key === ' ') {
      showToast();
      event.preventDefault();
    }
  });
}

function renderState() {
  const fill = q('#progress rect');
  if (fill) fill.setAttribute('width', String(302 * progress / 68));
  const percent = q('#progress text');
  if (percent) percent.textContent = `${progress}%`;
  qa('#rating use').forEach((star, index) => star.setAttribute('href', index < rating ? '#star' : '#staroff'));
  const switchGroup = q('#switches');
  if (switchGroup) switchGroup.style.filter = switchOn ? '' : 'grayscale(.85) brightness(.7)';
  setText();
}

let toastTimer;
function showToast() {
  const toast = q('#toast');
  if (!toast) return;
  toast.classList.remove('toast-hidden');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.add('toast-hidden'), 2200);
}
