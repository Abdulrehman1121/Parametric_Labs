with open('script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Update DOMContentLoaded call list
old_dom = """document.addEventListener("DOMContentLoaded", () => {
  initHeader();
  initMobileNav();
  initCounters();
  initPortfolioFilters();
  initContactForm();
  initChatbot();
  initFAQ();
});"""

new_dom = """document.addEventListener("DOMContentLoaded", () => {
  initHeader();
  initMobileNav();
  initScrollReveals();
  initBrandTicker();
  initCounters();
  initPortfolioFilters();
  initContactForm();
  initChatbot();
  initFAQ();
});"""

if old_dom in js:
    js = js.replace(old_dom, new_dom)
    print("Updated DOMContentLoaded in script.js")
else:
    print("Warning: old_dom not found")

# 2. Update initHeader to execute initial check
old_init_header = """function initHeader() {
  const header = document.querySelector(".site-header");
  if (!header) return;

  window.addEventListener("scroll", () => {
    if (window.scrollY > 20) {
      header.classList.add("header-scrolled");
    } else {
      header.classList.remove("header-scrolled");
    }
  }, { passive: true });
}"""

new_init_header = """function initHeader() {
  const header = document.querySelector(".site-header");
  if (!header) return;

  const handleHeaderScroll = () => {
    if (window.scrollY > 20) {
      header.classList.add("header-scrolled");
    } else {
      header.classList.remove("header-scrolled");
    }
  };

  window.addEventListener("scroll", handleHeaderScroll, { passive: true });
  // Initial check on load or page restoration
  handleHeaderScroll();
}

/* ==========================================================================
   SCROLL REVEALS & BRAND TICKER CONTROLS
   ========================================================================== */

function initScrollReveals() {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) {
    document.querySelectorAll(".reveal-on-scroll, .stagger-grid, .process-layout-track, .section-header-reveal").forEach(el => {
      el.classList.add("is-revealed");
    });
    return;
  }

  // Progressive enhancement marker
  document.documentElement.classList.add("js-reveal-ready");

  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-revealed");
        observer.unobserve(entry.target);
      }
    });
  }, {
    threshold: 0.15,
    rootMargin: "0px 0px -40px 0px"
  });

  const targets = document.querySelectorAll(".reveal-on-scroll, .stagger-grid, .process-layout-track, .section-header-reveal");
  targets.forEach(target => revealObserver.observe(target));
}

function initBrandTicker() {
  const tickerSection = document.querySelector(".brand-strip-section");
  const track = document.getElementById("ticker-track") || document.querySelector(".ticker-track");
  const pauseBtn = document.getElementById("ticker-pause-btn");
  if (!tickerSection || !track) return;

  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) {
    track.classList.add("paused");
    if (pauseBtn) {
      pauseBtn.setAttribute("aria-pressed", "true");
      pauseBtn.setAttribute("aria-label", "Resume brand ticker");
    }
    return;
  }

  let userPaused = false;

  if (pauseBtn) {
    const pauseIcon = pauseBtn.querySelector(".icon-pause");
    const playIcon = pauseBtn.querySelector(".icon-play");

    pauseBtn.addEventListener("click", () => {
      userPaused = !userPaused;
      track.classList.toggle("paused", userPaused);
      tickerSection.classList.toggle("is-paused", userPaused);
      pauseBtn.setAttribute("aria-pressed", userPaused ? "true" : "false");
      pauseBtn.setAttribute("aria-label", userPaused ? "Resume brand ticker" : "Pause brand ticker");
      if (pauseIcon && playIcon) {
        pauseIcon.style.display = userPaused ? "none" : "block";
        playIcon.style.display = userPaused ? "block" : "none";
      }
      announceStatus(userPaused ? "Brand ticker animation paused." : "Brand ticker animation resumed.");
    });
  }

  // Pause continuous animation when offscreen to conserve CPU/GPU cycles
  const tickerObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (!userPaused) {
        if (entry.isIntersecting) {
          track.classList.remove("paused");
        } else {
          track.classList.add("paused");
        }
      }
    });
  }, { threshold: 0.05 });

  tickerObserver.observe(tickerSection);
}"""

if old_init_header in js:
    js = js.replace(old_init_header, new_init_header)
    print("Updated initHeader and added scroll reveal & ticker in script.js")
else:
    print("Warning: old_init_header not found")

# 3. Update initCounters & animateCounters
old_counters = """function initCounters() {
  const statsBox = document.getElementById("stats-banner");
  if (!statsBox) return;

  let hasAnimated = false;
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting && !hasAnimated) {
        hasAnimated = true;
        animateCounters();
      }
    });
  }, { threshold: 0.3 });

  observer.observe(statsBox);
}

function animateCounters() {
  const counters = document.querySelectorAll(".stat-counter");
  const duration = 1600;

  counters.forEach(counter => {
    const target = parseFloat(counter.getAttribute("data-target"));
    const decimals = parseInt(counter.getAttribute("data-decimals") || "0", 10);
    const startTime = performance.now();

    function update(time) {
      const elapsed = time - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const ease = 1 - Math.pow(1 - progress, 3);
      const current = target * ease;
      counter.textContent = current.toFixed(decimals);

      if (progress < 1) {
        requestAnimationFrame(update);
      } else {
        counter.textContent = target.toFixed(decimals);
      }
    }
    requestAnimationFrame(update);
  });
}"""

new_counters = """function initCounters() {
  const statsBox = document.getElementById("stats-banner");
  if (!statsBox) return;

  const counters = statsBox.querySelectorAll(".stat-counter");
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (prefersReduced) {
    counters.forEach(counter => {
      const target = parseFloat(counter.getAttribute("data-target"));
      const decimals = parseInt(counter.getAttribute("data-decimals") || "0", 10);
      counter.textContent = target.toFixed(decimals);
    });
    return;
  }

  // Set visual text to 0 initially
  counters.forEach(c => c.textContent = "0");

  let hasAnimated = false;
  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach(entry => {
      if (entry.isIntersecting && !hasAnimated) {
        hasAnimated = true;
        animateCounters(counters);
        obs.unobserve(entry.target);
      }
    });
  }, { threshold: 0.25 });

  observer.observe(statsBox);
}

function animateCounters(counters) {
  const duration = 1200; // Finish within 1.2s

  counters.forEach(counter => {
    const target = parseFloat(counter.getAttribute("data-target"));
    const decimals = parseInt(counter.getAttribute("data-decimals") || "0", 10);
    const startTime = performance.now();

    function update(now) {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      // easeOutCubic
      const ease = 1 - Math.pow(1 - progress, 3);
      const current = target * ease;
      counter.textContent = current.toFixed(decimals);

      if (progress < 1) {
        requestAnimationFrame(update);
      } else {
        counter.textContent = target.toFixed(decimals);
      }
    }
    requestAnimationFrame(update);
  });
}"""

if old_counters in js:
    js = js.replace(old_counters, new_counters)
    print("Updated initCounters and animateCounters in script.js")
else:
    print("Warning: old_counters not found")

# 4. Update initPortfolioFilters
old_portfolio = """function initPortfolioFilters() {
  const filterBtns = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".project-card");
  if (!filterBtns.length || !cards.length) return;

  filterBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      filterBtns.forEach(b => {
        b.classList.remove("active");
        b.setAttribute("aria-selected", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-selected", "true");

      const filterVal = btn.getAttribute("data-filter").toLowerCase();

      cards.forEach(card => {
        const catString = card.getAttribute("data-category").toLowerCase();
        const matches = (filterVal === "all") || catString.split(" ").includes(filterVal);
        if (matches) {
          card.style.display = "flex";
        } else {
          card.style.display = "none";
        }
      });
    });
  });
}"""

new_portfolio = """function initPortfolioFilters() {
  const filterBtns = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".project-card");
  if (!filterBtns.length || !cards.length) return;

  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  filterBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      filterBtns.forEach(b => {
        b.classList.remove("active");
        b.setAttribute("aria-selected", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-selected", "true");

      const filterVal = btn.getAttribute("data-filter").toLowerCase();
      let matchCount = 0;

      cards.forEach(card => {
        const catString = (card.getAttribute("data-category") || "").toLowerCase();
        const matches = (filterVal === "all") || catString.split(" ").includes(filterVal);

        if (prefersReduced) {
          card.style.display = matches ? "flex" : "none";
          if (matches) matchCount++;
          return;
        }

        if (matches) {
          matchCount++;
          card.classList.remove("filter-anim-hidden");
          card.classList.remove("filter-anim-hide");
          card.classList.add("filter-anim-show");
        } else {
          card.classList.add("filter-anim-hide");
          card.classList.remove("filter-anim-show");
          setTimeout(() => {
            if (card.classList.contains("filter-anim-hide")) {
              card.classList.add("filter-anim-hidden");
            }
          }, 240);
        }
      });

      announceStatus(`Filter updated: showing ${matchCount} projects.`);
    });
  });
}"""

if old_portfolio in js:
    js = js.replace(old_portfolio, new_portfolio)
    print("Updated initPortfolioFilters in script.js")
else:
    print("Warning: old_portfolio not found")

with open('script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Saved updated script.js successfully")
