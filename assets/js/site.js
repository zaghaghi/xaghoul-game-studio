// Xaghoul: small progressive enhancements. Every page works without this file.

// Screenshot lightbox: any <button data-full="url" data-caption="..."> opens it.
(() => {
  const triggers = document.querySelectorAll("[data-full]");
  if (!triggers.length || !window.HTMLDialogElement) return;
  const dlg = document.createElement("dialog");
  dlg.className = "lightbox";
  dlg.innerHTML = '<button class="close" aria-label="Close">×</button><img alt=""><p></p>';
  document.body.append(dlg);
  const img = dlg.querySelector("img"), cap = dlg.querySelector("p");
  const all = [...triggers];
  let i = 0;
  const show = (n) => {
    i = (n + all.length) % all.length;
    const t = all[i];
    img.src = t.dataset.full;
    img.alt = t.querySelector("img")?.alt || "";
    cap.textContent = t.dataset.caption || img.alt;
  };
  all.forEach((t, n) => t.addEventListener("click", () => { show(n); dlg.showModal(); }));
  dlg.addEventListener("click", (e) => { if (e.target === dlg || e.target.classList.contains("close")) dlg.close(); });
  dlg.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") show(i + 1);
    if (e.key === "ArrowLeft") show(i - 1);
  });
})();

// Ghost Knights: the theme buttons recolour the page, as Settings does in the game.
(() => {
  const body = document.body;
  const buttons = document.querySelectorAll("[data-set-theme]");
  if (!body.classList.contains("t-ghost")) return;
  const KEY = "gk-theme";
  const apply = (name) => {
    if (name === "ink") delete body.dataset.theme; else body.dataset.theme = name;
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.setTheme === name)));
    try { localStorage.setItem(KEY, name); } catch {}
  };
  buttons.forEach((b) => b.addEventListener("click", () => apply(b.dataset.setTheme)));
  let saved = "ink";
  try { saved = localStorage.getItem(KEY) || "ink"; } catch {}
  apply(saved);
})();

// Trailers: a picture that becomes the YouTube player when pressed, so YouTube is not
// contacted before that. Without this file it is a link to the video.
document.querySelectorAll("[data-youtube]").forEach((a) => a.addEventListener("click", (e) => {
  if (e.metaKey || e.ctrlKey || e.shiftKey) return;
  e.preventDefault();
  const f = document.createElement("iframe");
  f.className = "yt";
  f.src = `https://www.youtube-nocookie.com/embed/${a.dataset.youtube}?autoplay=1&rel=0&playsinline=1`;
  f.title = a.dataset.title;
  f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
  f.allowFullscreen = true;
  f.referrerPolicy = "strict-origin-when-cross-origin";
  a.replaceWith(f);
  f.focus();
}));
// "Watch the trailer" goes to it and starts it.
document.querySelectorAll("[data-play]").forEach((b) => b.addEventListener("click", () => {
  const at = document.querySelector(b.getAttribute("href"));
  at?.querySelector("[data-youtube]")?.click();
  at?.querySelector("video")?.play();
}));

// Footer year.
document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
