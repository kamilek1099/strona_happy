// Każdy język ma własny adres (/, /pl/, /de/ …), więc teksty są w HTML-u.
const currentLang = document.documentElement.lang;

// ── EMOJI ROTATION ───────────────────────────────────────────────
const emojis = [
  '✈️', '🚀', '🚗', '⛵', '🛶', '🛸',
  '🍎', '🍾', '🎉', '🎊', '🎈', '🎆',
  '🌿', '🌸', '🌻', '🌼', '🌷', '🌹', '🌺', '🌾',
  '🌲', '🌳', '🌱', '🍀', '🍁', '🍂', '🍃', '🍄',
  '🦁', '🦋', '🐝', '🐟', '🐣', '🐞', '🦌', '🦚', '🦜',
  '📜', '🔑', '🔔', '🔋', '🔬', '🔮', '📖', '📚', '📝', '💡', '📸',
  '☀️', '🌈', '✨', '🌟', '🌙', '🌞', '⚡', '⛅', '🌠', '🌀', '🌌',
  '🏁', '🏃', '🏅', '🏆', '🎯', '🎲', '😄', '💪', '💚', '💛', '💜', '🧡',
];

let ei = Math.floor(Math.random() * emojis.length);
let emojiTimer = null;
const heroE = document.getElementById('heroEmoji');
if (heroE) heroE.textContent = emojis[ei];

function nextEmoji() {
  heroE.style.opacity = '0';
  heroE.style.transform = 'scale(0.6)';
  setTimeout(() => {
    let newEi;
    do {
      newEi = Math.floor(Math.random() * emojis.length);
    } while (newEi === ei);
    ei = newEi;
    heroE.textContent = emojis[ei];
    heroE.style.opacity = '';
    heroE.style.transform = '';
  }, 280);
}

function scheduleEmoji() {
  clearInterval(emojiTimer);
  emojiTimer = setInterval(nextEmoji, 7000);
}

if (heroE) {
  heroE.addEventListener('click', () => { nextEmoji(); scheduleEmoji(); });
  scheduleEmoji();
}

// ── THEMES ───────────────────────────────────────────────────────
const themes = {
  matcha: { bg: '#F5FAF0', btn: '#D8E8D0', col: '#6B8B5A' },
  cherry: { bg: '#FFF5FA', btn: '#FFE5F0', col: '#B85A7A' },
  lavender: { bg: '#F6F4FA', btn: '#DDD5EE', col: '#6B5B8B' },
  mango: { bg: '#FFF8E0', btn: '#FFE8B0', col: '#CC8F3A' },
  ocean: { bg: '#D8E8F0', btn: '#A8D0E8', col: '#4A7BA5' },
  jasmine: { bg: '#FFFEF8', btn: '#FAF0E3', col: '#A8956A' },
  forest: { bg: '#E8F0EC', btn: '#B8D4C0', col: '#1B4D2E' },
  coconut: { bg: '#F5F0E8', btn: '#E8D5B8', col: '#8B6B4A' },
};

const root = document.documentElement;

// Tapeta pod widgetem i powiadomieniem: na przemian różowa i zielona, tak
// żeby widget nie zlewał się z tłem. ?wp=pink / ?wp=green wymusza jedną
// wersję dla wszystkich motywów (do porównania).
let currentTheme = 'matcha';
const wallpaperFor = { matcha: 'pink', ocean: 'pink', forest: 'pink', lavender: 'pink',
  cherry: 'green', mango: 'green', jasmine: 'green', coconut: 'green' };
const forcedWp = new URLSearchParams(location.search).get('wp');

// Polska wersja strony pokazuje polskie zrzuty. Polskie powiadomienie jest
// tylko na różowej tapecie (zielonej tapety nie da się już odtworzyć).
function screenSrc(kind, theme, lang = currentLang) {
  const wp = (forcedWp === 'pink' || forcedWp === 'green') ? forcedWp : wallpaperFor[theme];
  const pl = lang === 'pl' ? '-pl' : '';
  if (kind === 'notification') return pl ? '/screens/notification-pink-pl.webp' : `/screens/notification-${wp}.webp`;
  if (kind === 'widget') return `/screens/widget-${wp}-${theme}${pl}.webp`;
  return `/screens/${kind}-${theme}${pl}.webp`;
}

// Nowy zrzut nakłada się na stary i przenika w tym samym tempie co kolor
// strony; kolejne telefony startują chwilę po sobie (animacja w CSS).
function updateScreens(theme = currentTheme) {
  currentTheme = theme;
  document.querySelectorAll('.phone-screen[data-screen]').forEach((screen, i) => {
    const src = screenSrc(screen.dataset.screen, theme);
    const current = screen.lastElementChild;
    if (current.getAttribute('src') === src) return;
    const img = new Image();
    img.alt = current.alt;
    img.className = 'incoming';
    const show = () => setTimeout(() => {
      screen.appendChild(img);
      setTimeout(() => {
        while (screen.firstElementChild !== img) screen.firstElementChild.remove();
        // gdyby karta była w tle i animacja nie ruszyła, zrzut i tak zostaje widoczny
        img.classList.remove('incoming');
      }, 550);
    }, i * 40);
    img.onload = show;
    img.src = src;
  });
}

// Po załadowaniu strony dociągamy w tle zrzuty pozostałych motywów, żeby
// przełączanie kolorów nie czekało na sieć.
window.addEventListener('load', () => {
  if (!document.querySelector('.swatch')) return;
  setTimeout(() => {
    Object.keys(themes).forEach(theme =>
      ['quote', 'widget', 'settings', 'notification'].forEach(kind => { new Image().src = screenSrc(kind, theme); }));
  }, 1500);
});

function applyTheme(name) {
  const t = themes[name];
  root.style.setProperty('--bg', t.bg);
  root.style.setProperty('--btn', t.btn);
  root.style.setProperty('--col', t.col);
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', t.bg);
  updateScreens(name);
}

document.querySelectorAll('.swatch').forEach(sw => {
  sw.addEventListener('click', () => {
    document.querySelectorAll('.swatch').forEach(s => {
      s.classList.remove('active');
      s.style.boxShadow = '';
    });
    sw.classList.add('active');
    const t = themes[sw.dataset.theme];
    sw.style.boxShadow = `0 0 0 3px ${t.bg}, 0 0 0 5px ${t.col}`;
    applyTheme(sw.dataset.theme);
    localStorage.setItem('bhe_theme', sw.dataset.theme);
  });
});

// Wczytaj zapisany motyw
const savedTheme = localStorage.getItem('bhe_theme');
if (savedTheme && themes[savedTheme]) {
  applyTheme(savedTheme);
  const sw = document.querySelector(`.swatch[data-theme="${savedTheme}"]`);
  if (sw) {
    document.querySelectorAll('.swatch').forEach(s => { s.classList.remove('active'); s.style.boxShadow = ''; });
    sw.classList.add('active');
    const t = themes[savedTheme];
    sw.style.boxShadow = `0 0 0 3px ${t.bg}, 0 0 0 5px ${t.col}`;
  }
} else {
  updateScreens('matcha');
}

// ── SCROLL REVEAL ────────────────────────────────────────────────
const obs = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('shown'); });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
