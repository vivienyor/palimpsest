document.addEventListener("nav", async () => {
  const container = document.getElementById("vsci-stream-container");
  if (!container) return;

  const folderFilter = container.dataset.folder || "all";

  container.innerHTML = `
    <div id="lang-filters" style="margin: 1rem 0; display: flex; gap: 0.6rem; flex-wrap: wrap; font-family: var(--codeFont); font-size: 0.9rem;">
      <button class="lang-btn active" data-lang="all" style="cursor:pointer; padding: 4px 10px; border-radius: 4px; border: 1px solid var(--lightgray); background: var(--highlight); font-weight: bold;">All (0)</button>
      <button class="lang-btn" data-lang="en" style="cursor:pointer; padding: 4px 10px; border-radius: 4px; border: 1px solid var(--lightgray); background: transparent;">EN (0)</button>
      <button class="lang-btn" data-lang="ru" style="cursor:pointer; padding: 4px 10px; border-radius: 4px; border: 1px solid var(--lightgray); background: transparent;">RU (0)</button>
      <button class="lang-btn" data-lang="fr" style="cursor:pointer; padding: 4px 10px; border-radius: 4px; border: 1px solid var(--lightgray); background: transparent;">FR (0)</button>
      <button class="lang-btn" data-lang="es" style="cursor:pointer; padding: 4px 10px; border-radius: 4px; border: 1px solid var(--lightgray); background: transparent;">ES (0)</button>
    </div>
    <ul id="chronicle-list" style="list-style: none; padding-left: 0;">
      <li>Loading chronicle stream...</li>
    </ul>
  `;

  const listEl = document.getElementById("chronicle-list");

  function parseFilename(slug) {
    const fileName = slug.split("/").pop();
    const match = fileName.match(/^(en|ru|fr|es)_(\d{2})-(\d{2})-(\d{4})_/i);
    if (match) {
      const lang = match[1].toLowerCase();
      const day = match[2];
      const month = match[3];
      const year = match[4];
      return {
        lang,
        dateStr: `${day}-${month}-${year}`,
        dateObj: new Date(`${year}-${month}-${day}T00:00:00`),
      };
    }
    return {
      lang: "en",
      dateStr: "",
      dateObj: new Date(0),
    };
  }

  try {
    const res = await fetch("/palimpsest/static/contentIndex.json");
    const data = await res.json();

    const allowedFolders = ["geopolitics/", "macroeconomics/", "technorealism/"];

    const posts = Object.entries(data)
      .filter(([slug]) => {
        if (slug.endsWith("/index") || slug === "index" || slug === "about") return false;
        if (folderFilter === "all") {
          return allowedFolders.some((f) => slug.startsWith(f));
        }
        return slug.startsWith(`${folderFilter}/`);
      })
      .map(([slug, item]) => {
        const parsed = parseFilename(slug);
        return {
          slug,
          title: item.title || slug.split("/").pop(),
          lang: parsed.lang,
          dateObj: parsed.dateObj,
          dateStr: parsed.dateStr,
        };
      })
      .sort((a, b) => b.dateObj - a.dateObj);

    const counts = { all: posts.length, en: 0, ru: 0, fr: 0, es: 0 };
    posts.forEach((p) => {
      if (counts[p.lang] !== undefined) counts[p.lang]++;
    });

    container.querySelectorAll(".lang-btn").forEach((btn) => {
      const l = btn.dataset.lang;
      const label = l === "all" ? "All" : l.toUpperCase();
      btn.textContent = `${label} (${counts[l] ?? 0})`;
    });

    function render(filterLang) {
      const filtered = filterLang === "all" ? posts : posts.filter((p) => p.lang === filterLang);
      if (filtered.length === 0) {
        listEl.innerHTML = `<li style="color: var(--gray);">No publications in this language yet.</li>`;
        return;
      }
      listEl.innerHTML = filtered
        .map(
          (p) => `
        <li style="margin-bottom: 0.6rem;">
          ${p.dateStr ? `<code>${p.dateStr}</code> | ` : ""}
          <strong>${p.lang.toUpperCase()}</strong> | 
          <a href="/palimpsest/${p.slug}">${p.title}</a>
        </li>
      `
        )
        .join("");
    }

    render("all");

    container.querySelectorAll(".lang-btn").forEach((btn) => {
      btn.onclick = () => {
        container.querySelectorAll(".lang-btn").forEach((b) => {
          b.style.background = "transparent";
          b.style.fontWeight = "normal";
        });
        btn.style.background = "var(--highlight)";
        btn.style.fontWeight = "bold";
        render(btn.dataset.lang);
      };
    });
  } catch (e) {
    listEl.innerHTML = "<li>Stream initialized. Add articles to folders to populate.</li>";
  }
});
