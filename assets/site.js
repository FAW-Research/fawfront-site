// Links to the earlier in-page governance sections go to the groups' own pages.
(function () {
  const moved = { "ethics-committee": "ethics-committee/", "advisory-group": "advisory-group/" };
  const id = window.location.hash.slice(1);
  if (/\/research-governance\/$/.test(window.location.pathname) && moved[id]) window.location.replace(moved[id]);
})();

// Links to the earlier single Guidance page go to its two new pages.
(function () {
  if (!/\/guidance\/$/.test(window.location.pathname)) return;
  const id = window.location.hash.slice(1);
  const branches = ["educational-research", "send-and-inclusion", "professional-development", "research-journals", "reading-motto"];
  if (id === "school-guidance") window.location.replace("school-documents/");
  else if (id === "research-evidence") window.location.replace("research-evidence/");
  else if (branches.includes(id)) window.location.replace("research-evidence/#" + id);
})();

// Visitors may have links to a branch from the earlier, single-page charter.
function followPreviousCharterLink() {
  const id = window.location.hash.slice(1);
  if (!["charter-engage", "charter-conduct", "charter-reflect"].includes(id)) return;
  const link = document.getElementById(id);
  if (link && link.matches("a.branch-choice")) window.location.replace(link.href);
}

window.addEventListener("hashchange", followPreviousCharterLink);
followPreviousCharterLink();

// The published site and the portable preview share the same stage selection.
function showPathwayStage(section) {
  const article = document.querySelector(".pathway-content");
  if (!article) return;
  const panels = [...article.querySelectorAll(".stage-panel")];
  const selected = panels.find(panel => panel.id === section);
  if (section && !selected && section !== "project-stages") return;

  for (const panel of panels) panel.classList.toggle("is-selected", panel === selected);
  for (const link of document.querySelectorAll(".pathway ol a")) {
    const stage = link.hash.split("#").pop();
    if (selected && stage === selected.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

function readStageFragment() {
  const fragment = window.location.hash.slice(1);
  if (fragment.startsWith("/")) return;
  showPathwayStage(fragment);
  showEvidenceBranch(fragment);
}

function showEvidenceBranch(section) {
  const tree = document.querySelector(".evidence-tree");
  if (!tree) return;
  const panels = [...document.querySelectorAll(".evidence-panel")];
  const selected = panels.find(panel => panel.id === section);
  if (section && !selected && section !== "research-evidence") return;
  for (const panel of panels) panel.classList.toggle("is-selected", panel === selected);
  for (const link of tree.querySelectorAll("a")) {
    if (selected && link.hash.split("#").pop() === selected.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

window.addEventListener("hashchange", readStageFragment);
readStageFragment();

// Pupils and families: show the section for the card chosen, and mark that card.
function showFamilySection() {
  const cards = [...document.querySelectorAll(".family-card")];
  if (!cards.length) return;
  const id = window.location.hash.slice(1);
  for (const panel of document.querySelectorAll(".family-panel")) panel.classList.toggle("is-selected", panel.id === id);
  for (const card of cards) {
    if (card.hash === "#" + id) card.setAttribute("aria-current", "true");
    else card.removeAttribute("aria-current");
  }
}

window.addEventListener("hashchange", showFamilySection);
showFamilySection();

// The Guidance menu: close it with Escape or a click elsewhere, and keep it inside the window.
for (const group of document.querySelectorAll(".nav-group")) {
  document.addEventListener("click", event => { if (!group.contains(event.target)) group.open = false; });
  group.addEventListener("keydown", event => {
    if (event.key === "Escape" && group.open) { group.open = false; group.querySelector("summary").focus(); }
  });
  // Keep the open menu inside the window (tablet widths put the Guidance item near the right edge).
  // Before it opens, choose which side to open towards; once open, nudge it if it still sticks out.
  const placeMenu = () => {
    const rem = parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
    const width = document.documentElement.clientWidth;
    const item = group.getBoundingClientRect();
    const menuWidth = Math.min(26 * rem, width * 0.92);
    group.classList.toggle("menu-end", item.left + menuWidth > width - 8 && item.right - menuWidth >= 8);
  };
  placeMenu();
  window.addEventListener("resize", placeMenu);
  group.querySelector("summary").addEventListener("click", () => { if (!group.open) placeMenu(); });
  group.addEventListener("toggle", () => {
    const menu = group.querySelector(".nav-menu");
    if (!menu) return;
    menu.style.transform = "";
    if (!group.open || getComputedStyle(menu).position !== "absolute") return;
    const box = menu.getBoundingClientRect();
    const width = document.documentElement.clientWidth; // the layout width, which stays put if a phone or tablet zooms out
    const gap = 8;
    const shift = box.right > width - gap ? width - gap - box.right : (box.left < gap ? gap - box.left : 0);
    if (shift) menu.style.transform = "translateX(" + Math.round(shift) + "px)";
  });
}

// Back link: return to the page the visitor came from on this site; otherwise keep the parent page link.
// While an in-page view is open (a family section, a project stage or a research branch), it returns to that view's chooser.
(function () {
  const link = document.querySelector(".back-link");
  if (!link) return;
  const label = link.querySelector(".back-link-label");
  const page = { href: link.getAttribute("href"), text: label.textContent, history: false };
  const data = document.getElementById("page-labels");
  if (data && document.referrer) {
    try {
      const from = new URL(document.referrer);
      const known = JSON.parse(data.textContent)[from.pathname];
      if (from.origin === window.location.origin && from.pathname !== window.location.pathname && known) {
        page.href = from.pathname + from.search + from.hash;
        page.text = known;
        page.history = true;
      }
    } catch (error) { /* keep the parent page link */ }
  }
  const views = [
    [".family-panel", "#choose-heading", (document.getElementById("choose-heading") || {}).textContent || "Who is this for?"],
    [".stage-panel", "#project-stages", "Project stages"],
    [".evidence-panel", "#research-evidence", "Research evidence tree"]
  ];
  let view = null;
  let moved = false;
  function update() {
    const id = window.location.hash.slice(1);
    const target = id && !id.startsWith("/") ? document.getElementById(id) : null;
    view = target ? views.find(([selector]) => target.matches(selector)) : null;
    link.setAttribute("href", view ? view[1] : page.href);
    label.textContent = view ? view[2] : page.text;
  }
  link.addEventListener("click", event => {
    // Going back through history is only safe before any in-page moves; afterwards follow the link.
    if (!view && page.history && !moved && window.history.length > 1) { event.preventDefault(); window.history.back(); }
  });
  window.addEventListener("hashchange", () => { moved = true; update(); });
  update();
})();

// Copy the research email address, for devices with no mail app set up.
for (const button of document.querySelectorAll(".copy-email")) {
  if (!navigator.clipboard) continue;
  button.hidden = false;
  const status = button.parentElement.querySelector(".copy-status");
  button.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(button.dataset.email); status.textContent = "Address copied"; }
    catch (error) { status.textContent = "Select the address to copy it"; }
    setTimeout(() => { status.textContent = ""; }, 4000);
  });
}

// Back to top: show it only once the visitor has scrolled past most of the first screen.
(function () {
  const button = document.querySelector(".to-top");
  if (!button) return;
  let ticking = false;
  function update() {
    ticking = false;
    button.classList.toggle("is-hidden", window.scrollY < window.innerHeight * 0.75);
  }
  window.addEventListener("scroll", () => { if (!ticking) { ticking = true; window.requestAnimationFrame(update); } }, { passive: true });
  window.addEventListener("resize", update);
  update();
})();
