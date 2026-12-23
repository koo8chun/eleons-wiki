(function () {
  const toggle = document.querySelector("[data-nav-toggle]");
  const mobile = document.querySelector("[data-nav-mobile]");
  if (toggle && mobile) {
    toggle.addEventListener("click", () => {
      const open = mobile.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const code = btn.getAttribute("data-copy") || "";
      try {
        await navigator.clipboard.writeText(code);
        const prev = btn.textContent;
        btn.textContent = "Copied";
        setTimeout(() => {
          btn.textContent = prev;
        }, 1200);
      } catch (_) {
        btn.textContent = "Select & copy";
      }
    });
  });

  const filterInput = document.querySelector("[data-eleon-filter]");
  if (filterInput) {
    const rows = Array.from(document.querySelectorAll("[data-eleon-row]"));
    const countEl = document.querySelector("[data-eleon-count]");
    const apply = () => {
      const q = (filterInput.value || "").trim().toLowerCase();
      let shown = 0;
      rows.forEach((row) => {
        const hay = row.getAttribute("data-filter") || "";
        const ok = !q || hay.includes(q);
        row.hidden = !ok;
        if (ok) shown += 1;
      });
      if (countEl) {
        countEl.textContent = q
          ? `Showing ${shown} of ${rows.length}`
          : `${rows.length} Eleons listed`;
      }
    };
    filterInput.addEventListener("input", apply);
    apply();
  }

  const searchInput = document.querySelector("[data-site-search]");
  if (searchInput) {
    const results = document.querySelector("[data-search-results]");
    const status = document.querySelector("[data-search-status]");
    let index = [];

    const render = (items, q) => {
      if (!results) return;
      if (!items.length) {
        results.innerHTML = `<div class="panel"><p style="margin:0">No matches for “${q.replace(/</g, "&lt;")}”.</p></div>`;
        return;
      }
      results.innerHTML = items
        .slice(0, 40)
        .map(
          (it) =>
            `<a class="card search-hit" href="${it.url}"><h3>${it.title}</h3><p>${it.blurb || ""}</p><p class="meta">${it.url}</p></a>`
        )
        .join("");
    };

    const run = () => {
      const q = (searchInput.value || "").trim().toLowerCase();
      if (!q) {
        if (status) status.textContent = `${index.length} pages indexed — type to filter`;
        render(index.slice(0, 12), "");
        return;
      }
      const hits = index.filter((it) => {
        const hay = `${it.title} ${it.blurb || ""} ${it.url}`.toLowerCase();
        return hay.includes(q);
      });
      if (status) status.textContent = `${hits.length} result${hits.length === 1 ? "" : "s"}`;
      render(hits, q);
    };

    fetch("/search-index.json")
      .then((r) => r.json())
      .then((data) => {
        index = Array.isArray(data) ? data : [];
        if (status) status.textContent = `${index.length} pages indexed`;
        const params = new URLSearchParams(window.location.search);
        const q = params.get("q");
        if (q) {
          searchInput.value = q;
        }
        run();
      })
      .catch(() => {
        if (status) status.textContent = "Could not load search index.";
      });

    searchInput.addEventListener("input", run);
  }
})();
