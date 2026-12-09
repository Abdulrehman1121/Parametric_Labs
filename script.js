/**
 * PARAMETRIC LABS — INTERACTION ENGINE
 * Australian Digital Design & Engineering Consultancy
 * Minimal, Accessible, High-Performance Vanilla JavaScript
 */

// 6 Approved Concept Projects for Portfolio
const portfolioProjects = [
  {
    id: 1,
    title: "AeroVane — Turbine Engineering",
    category: "cad",
    badge: "CAD & SIMULATION",
    service: "Engineering & CAD Solutions",
    image: "assets/images/portfolio-01.webp",
    desc: "Advanced structural simulation and mechanical design exploration for aerodynamic titanium blades.",
    objective: "Minimise parasitic blade drag and prevent flutter resonance under extreme offshore wind shear.",
    approach: "Generated organic aerodynamic contours with finite element stress verification, lowering fatigue strain by 32%.",
    deliverables: "Parametric CAD Assembly, FEA Heatmaps, STEP Tooling Blueprints, Australian Standards Documentation."
  },
  {
    id: 2,
    title: "Forma House — Architectural Visualization",
    category: "architecture",
    badge: "ARCHITECTURE",
    service: "Civil & Architectural Design",
    image: "assets/images/portfolio-02.webp",
    desc: "Contemporary architecture brought to life through realistic natural lighting and material visualization.",
    objective: "Communicate daylight ingress and environmental materiality to secure municipal council development approval.",
    approach: "Crafted photometric sun-angle studies and accurate physical material shaders, accelerating planning approval.",
    deliverables: "High-Res Architectural Renders, Day/Dusk Lighting Studies, Architectural Exterior Visuals."
  },
  {
    id: 3,
    title: "MotionLab — Product Animation",
    category: "3d",
    badge: "3D ANIMATION",
    service: "3D Animation & Digital Assets",
    image: "assets/images/portfolio-03.webp",
    desc: "Precision product storytelling through immersive 3D mechanical animation and exploded assembly views.",
    objective: "Illustrate intricate internal mechanical linkages and gear ratios for international consumer electronics launch.",
    approach: "Engineered high-poly mechanical assemblies with cinema-grade motion paths and physical depth-of-field shaders.",
    deliverables: "60fps 4K Motion Asset, Exploded Gear Rigging, Interactive Web 3D Assets, Product Stills."
  },
  {
    id: 4,
    title: "NexaFlow — AI Automation",
    category: "ai",
    badge: "AI AUTOMATION",
    service: "AI Automation Solutions",
    image: "assets/images/portfolio-04.webp",
    desc: "A streamlined digital workflow concept for modern automated engineering and logistics operations.",
    objective: "Eliminate repetitive inventory routing bottlenecks between disparate ERP systems and warehouse operations.",
    approach: "Architected automated webhook triggers and a visual pipeline dashboard to sync real-time logistics telemetry.",
    deliverables: "Automated Routing Architecture, Webhook Connectors, Operational Telemetry Dashboard."
  },
  {
    id: 5,
    title: "Vertex Digital — Website Experience",
    category: "web",
    badge: "WEB DEVELOPMENT",
    service: "Website Design & Development",
    image: "assets/images/portfolio-05.webp",
    desc: "A modern business website concept built for telemetry clarity, real-time metrics, and effortless usability.",
    objective: "Present complex real-time grid telemetry without frame rate stutter or visual clutter.",
    approach: "Developed a lightweight, accessible front-end interface with strict typographic hierarchy and instant response.",
    deliverables: "Responsive Web Application, Real-Time Charting Module, Accessible UI System, Fast Static Assets."
  },
  {
    id: 6,
    title: "PrecisionForm — Industrial Design",
    category: "3d cad",
    badge: "INDUSTRIAL DESIGN",
    service: "3D Modeling & Visualization",
    image: "assets/images/portfolio-06.webp",
    desc: "Product development, ergonomic refinement, and CAD visualization from concept geometry to presentation.",
    objective: "Design a human-centered ergonomic enclosure suitable for rapid injection moulding and aluminium casting.",
    approach: "Iterated surface curvature comb analysis in SolidWorks to ensure optimal draft angles and refined aesthetic appeal.",
    deliverables: "SolidWorks Solid Models, CNC Tooling Data, Photorealistic Render Suite, Packaging CAD Models."
  }
];

let uploadedFiles = [];
let lastFocusedElement = null;

// Initialize on DOM Ready
document.addEventListener("DOMContentLoaded", () => {
  initHeader();
  initMobileNav();
  initScrollReveals();
  initBrandTicker();
  initPortfolio();
  initTestimonials();
  initContactForm();
  initAutoYear();
});

/* ==========================================================================
   01. HEADER & STICKY NAVIGATION
   ========================================================================== */
function initHeader() {
  const header = document.querySelector(".site-header");
  if (!header) return;

  const handleScroll = () => {
    if (window.scrollY > 20) {
      header.classList.add("header-scrolled");
    } else {
      header.classList.remove("header-scrolled");
    }
  };

  window.addEventListener("scroll", handleScroll, { passive: true });
  handleScroll();
}

function initMobileNav() {
  const toggleBtn = document.getElementById("mobile-toggle");
  const mainNav = document.getElementById("main-nav");
  if (!toggleBtn || !mainNav) return;

  function toggleMenu(forceState) {
    const isCurrentlyActive = mainNav.classList.contains("active");
    const newState = forceState !== undefined ? forceState : !isCurrentlyActive;
    
    mainNav.classList.toggle("active", newState);
    toggleBtn.setAttribute("aria-expanded", newState ? "true" : "false");

    if (newState) {
      const firstLink = mainNav.querySelector("a");
      if (firstLink) firstLink.focus();
    }
  }

  toggleBtn.addEventListener("click", () => toggleMenu());

  // Close on Escape
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && mainNav.classList.contains("active")) {
      toggleMenu(false);
      toggleBtn.focus();
    }
  });

  // Close on link click
  mainNav.querySelectorAll("a").forEach(link => {
    link.addEventListener("click", () => toggleMenu(false));
  });
}

/* ==========================================================================
   02. SCROLL REVEALS (RESTRICTED TO LIGHT THEME PALETTE)
   ========================================================================== */
function initScrollReveals() {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) {
    document.querySelectorAll(".reveal-on-scroll, .stagger-grid").forEach(el => {
      el.classList.add("is-revealed");
    });
    return;
  }

  document.documentElement.classList.add("js-reveal-ready");

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-revealed");
        obs.unobserve(entry.target);
      }
    });
  }, {
    threshold: 0.15,
    rootMargin: "0px 0px -40px 0px"
  });

  document.querySelectorAll(".reveal-on-scroll, .stagger-grid").forEach(target => {
    observer.observe(target);
  });
}

/* ==========================================================================
   03. BRAND TICKER (ANIMATED PHILOSOPHY STRIP)
   ========================================================================== */
function initBrandTicker() {
  const section = document.querySelector(".brand-strip-section");
  const track = document.getElementById("ticker-track");
  const pauseBtn = document.getElementById("ticker-pause-btn");
  if (!section || !track) return;

  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) {
    track.classList.add("paused");
    if (pauseBtn) pauseBtn.setAttribute("aria-pressed", "true");
    return;
  }

  let isPaused = false;

  if (pauseBtn) {
    const pauseIcon = pauseBtn.querySelector(".icon-pause");
    const playIcon = pauseBtn.querySelector(".icon-play");

    pauseBtn.addEventListener("click", () => {
      isPaused = !isPaused;
      track.classList.toggle("paused", isPaused);
      pauseBtn.setAttribute("aria-pressed", isPaused ? "true" : "false");
      pauseBtn.setAttribute("aria-label", isPaused ? "Resume brand ticker" : "Pause brand ticker");

      if (pauseIcon && playIcon) {
        pauseIcon.style.display = isPaused ? "none" : "block";
        playIcon.style.display = isPaused ? "block" : "none";
      }
      announceStatus(isPaused ? "Brand ticker paused." : "Brand ticker resumed.");
    });
  }

  // Pause ticker when offscreen to conserve CPU/GPU
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (!isPaused) {
        if (entry.isIntersecting) {
          track.classList.remove("paused");
        } else {
          track.classList.add("paused");
        }
      }
    });
  }, { threshold: 0.05 });

  obs.observe(section);
}

/* ==========================================================================
   04. PORTFOLIO FILTER & ACCESSIBLE LIGHTBOX
   ========================================================================== */
function initPortfolio() {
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
      let matchCount = 0;

      cards.forEach(card => {
        const cat = (card.getAttribute("data-category") || "").toLowerCase();
        const matches = (filterVal === "all") || cat.split(" ").includes(filterVal);

        if (matches) {
          matchCount++;
          card.style.display = "flex";
          setTimeout(() => {
            card.style.opacity = "1";
            card.style.transform = "none";
          }, 30);
        } else {
          card.style.opacity = "0";
          card.style.transform = "scale(0.96)";
          setTimeout(() => {
            card.style.display = "none";
          }, 240);
        }
      });

      announceStatus(`Filter updated: showing ${matchCount} projects.`);
    });
  });
}

function openLightbox(projectId) {
  const project = portfolioProjects.find(p => p.id === projectId);
  if (!project) return;

  lastFocusedElement = document.activeElement;

  const modal = document.getElementById("lightbox-modal");
  if (!modal) return;

  const imgEl = document.getElementById("lightbox-img");
  const catEl = document.getElementById("lightbox-cat");
  const titleEl = document.getElementById("lightbox-title");
  const descEl = document.getElementById("lightbox-desc");
  const objEl = document.getElementById("lightbox-objective");
  const appEl = document.getElementById("lightbox-approach");
  const delEl = document.getElementById("lightbox-deliverables");
  const ctaBtn = document.getElementById("lightbox-cta");

  if (imgEl) { imgEl.src = project.image; imgEl.alt = project.title; }
  if (catEl) catEl.textContent = project.badge;
  if (titleEl) titleEl.textContent = project.title;
  if (descEl) descEl.textContent = project.desc;
  if (objEl) objEl.textContent = project.objective;
  if (appEl) appEl.textContent = project.approach;
  if (delEl) delEl.textContent = project.deliverables;

  if (ctaBtn) {
    ctaBtn.href = `contact/?service=${encodeURIComponent(project.service)}`;
  }

  modal.classList.add("active");
  modal.setAttribute("aria-hidden", "false");
  document.body.style.overflow = "hidden";

  const closeBtn = modal.querySelector(".modal-close-light");
  if (closeBtn) closeBtn.focus();
}

function closeLightbox() {
  const modal = document.getElementById("lightbox-modal");
  if (!modal) return;

  modal.classList.remove("active");
  modal.setAttribute("aria-hidden", "true");
  document.body.style.overflow = "";

  if (lastFocusedElement && typeof lastFocusedElement.focus === "function") {
    lastFocusedElement.focus();
  }
}

// Global Modal Escape Listener
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    const lb = document.getElementById("lightbox-modal");
    if (lb && lb.classList.contains("active")) closeLightbox();

    const dm = document.getElementById("demo-status-modal");
    if (dm && dm.classList.contains("active")) closeDemoModal();
  }
});

/* ==========================================================================
   05. SIDE-BY-SIDE TESTIMONIALS SLIDER
   ========================================================================== */
function initTestimonials() {
  const slides = document.querySelectorAll(".testimonial-slide");
  const dots = document.querySelectorAll(".testimonial-dot");
  const prevBtn = document.getElementById("testimonial-prev");
  const nextBtn = document.getElementById("testimonial-next");
  const visualImg = document.getElementById("testimonial-visual-img");

  if (!slides.length) return;

  let currentIndex = 0;

  function showSlide(index) {
    if (index < 0) index = slides.length - 1;
    if (index >= slides.length) index = 0;
    currentIndex = index;

    slides.forEach((slide, i) => {
      slide.classList.toggle("active", i === currentIndex);
    });

    dots.forEach((dot, i) => {
      dot.classList.toggle("active", i === currentIndex);
      dot.setAttribute("aria-selected", i === currentIndex ? "true" : "false");
    });

    const activeSlide = slides[currentIndex];
    const newImgSrc = activeSlide.getAttribute("data-visual");
    if (visualImg && newImgSrc) {
      visualImg.style.opacity = "0.7";
      setTimeout(() => {
        visualImg.src = newImgSrc;
        visualImg.style.opacity = "1";
      }, 150);
    }
  }

  if (prevBtn) prevBtn.addEventListener("click", () => showSlide(currentIndex - 1));
  if (nextBtn) nextBtn.addEventListener("click", () => showSlide(currentIndex + 1));

  dots.forEach((dot, i) => {
    dot.addEventListener("click", () => showSlide(i));
  });
}

/* ==========================================================================
   06. CONTACT FORM & FILE DROPZONE (ACCESSIBLE INLINE VALIDATION)
   ========================================================================== */
function initContactForm() {
  const form = document.getElementById("quote-form");
  if (!form) return;

  // Pre-select service from URL parameter
  const urlParams = new URLSearchParams(window.location.search);
  const serviceParam = urlParams.get("service");
  const serviceSelect = document.getElementById("serviceSelect");

  if (serviceParam && serviceSelect) {
    const decoded = decodeURIComponent(serviceParam).toLowerCase();
    for (let opt of serviceSelect.options) {
      if (opt.value.toLowerCase().includes(decoded) || decoded.includes(opt.value.toLowerCase())) {
        opt.selected = true;
        break;
      }
    }
  }

  // Setup Drag & Drop File Zone
  const dropzone = document.getElementById("file-dropzone");
  const fileInput = document.getElementById("fileUpload");

  if (dropzone && fileInput) {
    dropzone.addEventListener("click", () => fileInput.click());

    ["dragenter", "dragover"].forEach(ev => {
      dropzone.addEventListener(ev, (e) => {
        e.preventDefault();
        dropzone.classList.add("dragover");
      });
    });

    ["dragleave", "drop"].forEach(ev => {
      dropzone.addEventListener(ev, (e) => {
        e.preventDefault();
        dropzone.classList.remove("dragover");
      });
    });

    dropzone.addEventListener("drop", (e) => {
      if (e.dataTransfer.files && e.dataTransfer.files.length) {
        handleFiles(e.dataTransfer.files);
      }
    });

    fileInput.addEventListener("change", (e) => {
      if (e.target.files && e.target.files.length) {
        handleFiles(e.target.files);
      }
    });
  }

  form.addEventListener("submit", handleFormSubmit);
}

function handleFiles(files) {
  const chipsContainer = document.getElementById("file-chips");
  const fileError = document.getElementById("file-error");
  const dropzone = document.getElementById("file-dropzone");
  const maxBytes = 50 * 1024 * 1024; // 50MB limit

  if (fileError) fileError.textContent = "";
  if (dropzone) dropzone.classList.remove("has-error");

  let oversizedCount = 0;

  Array.from(files).forEach(file => {
    if (file.size > maxBytes) {
      oversizedCount++;
      return;
    }
    uploadedFiles.push(file);

    const sizeStr = file.size > 1024 * 1024 
      ? (file.size / (1024 * 1024)).toFixed(1) + " MB"
      : Math.round(file.size / 1024) + " KB";

    const chip = document.createElement("div");
    chip.className = "file-chip";
    chip.innerHTML = `
      <span>${file.name} (${sizeStr})</span>
      <button type="button" aria-label="Remove ${file.name}" style="background:transparent;border:none;cursor:pointer;font-weight:bold;color:#17618C;font-size:1.1rem;line-height:1;padding:0 0.25rem;">&times;</button>
    `;

    chip.querySelector("button").addEventListener("click", () => {
      uploadedFiles = uploadedFiles.filter(f => f !== file);
      chip.remove();
      announceStatus(`Removed ${file.name}`);
    });

    chipsContainer.appendChild(chip);
  });

  if (oversizedCount > 0) {
    const msg = `${oversizedCount} file(s) exceeded the 50MB limit and could not be attached.`;
    if (fileError) fileError.textContent = msg;
    if (dropzone) dropzone.classList.add("has-error");
    announceStatus(msg);
  }
}

function clearFieldError(inputEl, errorEl) {
  if (inputEl) {
    inputEl.classList.remove("has-error");
    inputEl.removeAttribute("aria-invalid");
  }
  if (errorEl) {
    errorEl.textContent = "";
  }
}

function setFieldError(inputEl, errorEl, message) {
  if (inputEl) {
    inputEl.classList.add("has-error");
    inputEl.setAttribute("aria-invalid", "true");
  }
  if (errorEl) {
    errorEl.textContent = message;
  }
}

async function handleFormSubmit(e) {
  e.preventDefault();
  const form = e.target;
  const submitBtn = document.getElementById("submit-btn");

  const nameInput = form.fullName;
  const emailInput = form.email;
  const serviceSelect = form.service;
  const briefTextarea = form.projectBrief;

  const nameError = document.getElementById("fullName-error");
  const emailError = document.getElementById("email-error");
  const serviceError = document.getElementById("service-error");
  const briefError = document.getElementById("projectBrief-error");

  clearFieldError(nameInput, nameError);
  clearFieldError(emailInput, emailError);
  clearFieldError(serviceSelect, serviceError);
  clearFieldError(briefTextarea, briefError);

  let hasErrors = false;
  let firstInvalid = null;

  // Validate Name
  const nameVal = nameInput.value.trim();
  if (!nameVal || nameVal.length < 2) {
    setFieldError(nameInput, nameError, "Please enter your full name (minimum 2 characters).");
    if (!firstInvalid) firstInvalid = nameInput;
    hasErrors = true;
  }

  // Validate Email
  const emailVal = emailInput.value.trim();
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailVal || !emailRegex.test(emailVal)) {
    setFieldError(emailInput, emailError, "Please enter a valid business email address.");
    if (!firstInvalid) firstInvalid = emailInput;
    hasErrors = true;
  }

  // Validate Service
  const serviceVal = serviceSelect.value;
  if (!serviceVal) {
    setFieldError(serviceSelect, serviceError, "Please select a required service capability.");
    if (!firstInvalid) firstInvalid = serviceSelect;
    hasErrors = true;
  }

  // Validate Brief
  const briefVal = briefTextarea.value.trim();
  if (!briefVal || briefVal.length < 10) {
    setFieldError(briefTextarea, briefError, "Please provide a project brief with at least 10 characters.");
    if (!firstInvalid) firstInvalid = briefTextarea;
    hasErrors = true;
  }

  if (hasErrors) {
    firstInvalid.focus();
    announceStatus("Form validation failed. Please correct the highlighted errors.");
    return;
  }

  submitBtn.disabled = true;
  submitBtn.textContent = "Transmitting Request...";
  announceStatus("Transmitting quote request...");

  try {
    const formData = new FormData();
    formData.append("name", nameVal);
    formData.append("email", emailVal);
    formData.append("phone", (form.phone ? form.phone.value.trim() : ""));
    formData.append("service", serviceVal);
    formData.append("brief", briefVal);
    uploadedFiles.forEach(f => formData.append("files", f));

    const response = await fetch("/api/contact", {
      method: "POST",
      body: formData
    });

    if (response.ok) {
      showSubmissionSuccess();
      form.reset();
      uploadedFiles = [];
      const chips = document.getElementById("file-chips");
      if (chips) chips.innerHTML = "";
    } else {
      throw new Error("Serverless endpoint inactive");
    }
  } catch (err) {
    showDemoSetupModal(nameVal, emailVal, serviceVal, briefVal);
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Submit Quote Request";
  }
}

function showSubmissionSuccess() {
  const form = document.getElementById("quote-form");
  if (form) {
    const alertBox = document.createElement("div");
    alertBox.style.cssText = "background: #EAF6F9; border: 1.5px solid var(--color-teal); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem; text-align: center;";
    alertBox.setAttribute("role", "status");
    alertBox.innerHTML = `
      <h3 style="color: var(--color-navy); margin-bottom: 0.5rem; font-size: 1.25rem;">Quote Request Received</h3>
      <p style="color: var(--text-secondary); margin: 0; font-size: 0.95rem;">Thank you! Abdullah and our engineering team will review your specifications and reply within 24 hours.</p>
    `;
    form.parentNode.insertBefore(alertBox, form);
  }
  announceStatus("Quote request received successfully. Our engineering team will respond within 24 hours.");
}

function showDemoSetupModal(name, email, service, brief) {
  const modal = document.getElementById("demo-status-modal");
  if (!modal) {
    const mailto = `mailto:hello@parametriclabs.com.au?subject=Quote Request: ${encodeURIComponent(service)}&body=Name: ${encodeURIComponent(name)}%0D%0AEmail: ${encodeURIComponent(email)}%0D%0ABrief: ${encodeURIComponent(brief)}`;
    window.location.href = mailto;
    return;
  }

  modal.classList.add("active");
  modal.setAttribute("aria-hidden", "false");
  document.body.style.overflow = "hidden";

  const closeBtn = modal.querySelector(".modal-close-light");
  if (closeBtn) closeBtn.focus();
}

function closeDemoModal() {
  const modal = document.getElementById("demo-status-modal");
  if (modal) {
    modal.classList.remove("active");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }
}

function announceStatus(message) {
  const statusEl = document.getElementById("aria-status");
  if (statusEl) {
    statusEl.textContent = "";
    setTimeout(() => { statusEl.textContent = message; }, 50);
  }
}

/* ==========================================================================
   07. AUTO-UPDATING YEAR & CLEANUP
   ========================================================================== */
function initAutoYear() {
  const year = new Date().getFullYear();
  document.querySelectorAll(".current-year").forEach(el => {
    el.textContent = year;
  });
}
