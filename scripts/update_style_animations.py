with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Update .site-header & .header-scrolled
old_header = """.site-header {
  position: sticky;
  top: 0;
  left: 0;
  width: 100%;
  height: var(--header-height);
  background: var(--bg-header);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border-light);
  z-index: 1000;
  transition: box-shadow var(--transition-fast), background-color var(--transition-fast);
}

.header-scrolled {
  box-shadow: 0 4px 18px rgba(11, 37, 69, 0.08);
}"""

new_header = """.site-header {
  position: sticky;
  top: 0;
  left: 0;
  width: 100%;
  height: var(--header-height);
  background: var(--bg-header);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border-light);
  z-index: 1000;
  transition: height 0.3s cubic-bezier(0.22, 1, 0.36, 1),
              box-shadow 0.3s cubic-bezier(0.22, 1, 0.36, 1),
              background-color 0.3s ease;
}

.site-header.header-scrolled {
  height: 68px;
  box-shadow: 0 4px 20px rgba(11, 37, 69, 0.08);
  background: rgba(255, 255, 255, 0.96);
}

.site-header .navbar-brand-icon {
  transition: height 0.3s cubic-bezier(0.22, 1, 0.36, 1);
}

.site-header.header-scrolled .navbar-brand-icon {
  height: 46px;
  width: auto;
}"""

if old_header in css:
    css = css.replace(old_header, new_header)
    print("Updated site-header CSS")
else:
    print("Warning: old_header not found")

# 2. Add Animations, Stagger, Process Line, and Hover enhancements before prefers-reduced-motion
animation_rules = """
/* ==========================================================================
   SCROLL REVEAL & INTERACTIVE POLISH (RESTRICTED TO LIGHT THEME PALETTE)
   ========================================================================== */

/* Hero Load Sequence (Immediate rendering for LCP, soft 16px entrance) */
@keyframes heroSequenceFadeUp {
  0% {
    opacity: 0.35;
    transform: translateY(16px);
  }
  100% {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes heroImageReveal {
  0% {
    opacity: 0.6;
    transform: scale(1.03);
  }
  100% {
    opacity: 1;
    transform: scale(1);
  }
}

.hero-copy .tech-label {
  animation: heroSequenceFadeUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.04s backwards;
}
.hero-copy .hero-headline {
  animation: heroSequenceFadeUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.1s backwards;
}
.hero-copy .hero-subheading {
  animation: heroSequenceFadeUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.18s backwards;
}
.hero-copy .hero-cta-group {
  animation: heroSequenceFadeUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.26s backwards;
}
.hero-copy .hero-trust-badges {
  animation: heroSequenceFadeUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.34s backwards;
}

.hero-visual-card,
.hero-visual-col .hero-img-frame {
  animation: heroImageReveal 0.8s cubic-bezier(0.22, 1, 0.36, 1) 0.08s backwards;
  overflow: hidden;
}

/* Page Intro Headers across other pages */
.page-intro-header .badge,
.page-intro-header .tech-label {
  animation: heroSequenceFadeUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.04s backwards;
}
.page-intro-header h1 {
  animation: heroSequenceFadeUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.1s backwards;
}
.page-intro-header .section-lead {
  animation: heroSequenceFadeUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.18s backwards;
}

/* Blueprint Accent Line */
.blueprint-line-accent {
  display: block;
  width: 44px;
  height: 2px;
  background: linear-gradient(90deg, var(--color-ocean), var(--color-teal));
  border-radius: 1px;
  margin: 0.65rem 0 1.25rem;
  transform-origin: left center;
  transform: scaleX(0);
  transition: transform 0.8s cubic-bezier(0.22, 1, 0.36, 1) 0.15s;
}

.is-revealed .blueprint-line-accent,
.reveal-on-scroll.is-revealed .blueprint-line-accent,
.page-intro-header .blueprint-line-accent {
  transform: scaleX(1);
}

/* Progressive Enhancement: Base Scroll Reveal */
.reveal-on-scroll {
  opacity: 1;
  transform: none;
}

html.js-reveal-ready .reveal-on-scroll {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.55s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.55s cubic-bezier(0.22, 1, 0.36, 1);
  will-change: opacity, transform;
}

html.js-reveal-ready .reveal-on-scroll.is-revealed {
  opacity: 1;
  transform: none;
  will-change: auto;
}

/* Staggered Card Grid */
html.js-reveal-ready .stagger-grid > * {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.5s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.5s cubic-bezier(0.22, 1, 0.36, 1),
              box-shadow var(--transition-fast),
              border-color var(--transition-fast);
  will-change: opacity, transform;
}

html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(1) { transition-delay: 0ms; }
html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(2) { transition-delay: 70ms; }
html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(3) { transition-delay: 140ms; }
html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(4) { transition-delay: 210ms; }
html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(5) { transition-delay: 280ms; }
html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(6) { transition-delay: 350ms; }
html.js-reveal-ready .stagger-grid.is-revealed > *:nth-child(n+7) { transition-delay: 350ms; }

html.js-reveal-ready .stagger-grid.is-revealed > * {
  opacity: 1;
  transform: none;
  will-change: auto;
}

html.js-reveal-ready .stagger-grid.is-revealed > *:hover,
html.js-reveal-ready .stagger-grid.is-revealed > *:focus-within {
  transition-delay: 0ms !important;
}

/* Process Connecting Line */
.process-layout-track {
  position: relative;
}

.process-layout-track::before {
  content: '';
  position: absolute;
  top: 60px;
  left: 80px;
  right: 80px;
  height: 2px;
  background: linear-gradient(90deg, var(--color-ocean) 0%, var(--color-teal) 60%, var(--color-aqua) 100%);
  transform-origin: left center;
  transform: scaleX(0);
  transition: transform 1.1s cubic-bezier(0.22, 1, 0.36, 1) 0.15s;
  z-index: 0;
}

html.js-reveal-ready .process-layout-track.is-revealed::before {
  transform: scaleX(1);
}

.process-card-step {
  position: relative;
  z-index: 1;
  transition: transform var(--transition-fast), box-shadow var(--transition-fast), border-color var(--transition-fast);
}

html.js-reveal-ready .process-layout-track > .process-card-step {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.55s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.55s cubic-bezier(0.22, 1, 0.36, 1),
              box-shadow var(--transition-fast),
              border-color var(--transition-fast);
}

html.js-reveal-ready .process-layout-track.is-revealed > .process-card-step:nth-child(1) {
  opacity: 1;
  transform: none;
  transition-delay: 120ms;
}
html.js-reveal-ready .process-layout-track.is-revealed > .process-card-step:nth-child(2) {
  opacity: 1;
  transform: none;
  transition-delay: 240ms;
}
html.js-reveal-ready .process-layout-track.is-revealed > .process-card-step:nth-child(3) {
  opacity: 1;
  transform: none;
  transition-delay: 360ms;
}
html.js-reveal-ready .process-layout-track.is-revealed > .process-card-step:nth-child(4) {
  opacity: 1;
  transform: none;
  transition-delay: 480ms;
}

html.js-reveal-ready .process-layout-track.is-revealed > .process-card-step:hover,
html.js-reveal-ready .process-layout-track.is-revealed > .process-card-step:focus-within {
  transition-delay: 0ms !important;
}

@media (max-width: 991px) {
  .process-layout-track::before {
    top: 50px;
    bottom: 50px;
    left: 45px;
    right: auto;
    width: 2px;
    height: auto;
    transform-origin: top center;
    transform: scaleY(0);
    transition: transform 1.1s cubic-bezier(0.22, 1, 0.36, 1) 0.15s;
  }
  html.js-reveal-ready .process-layout-track.is-revealed::before {
    transform: scaleY(1);
  }
}

/* Brand Ticker Pause Control & Offscreen Management */
.brand-strip-section {
  position: relative;
}

.ticker-track.paused,
.brand-strip-section.is-paused .ticker-track,
.brand-strip-section:hover .ticker-track,
.brand-strip-section:focus-within .ticker-track {
  animation-play-state: paused;
}

.ticker-pause-btn {
  position: absolute;
  right: 1.25rem;
  top: 50%;
  transform: translateY(-50%);
  background: #FFFFFF;
  border: 1px solid var(--border-card);
  color: var(--color-navy);
  border-radius: var(--radius-full);
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  z-index: 5;
  box-shadow: var(--shadow-xs);
  transition: all var(--transition-fast);
}

.ticker-pause-btn:hover,
.ticker-pause-btn:focus-visible {
  border-color: var(--color-ocean);
  color: var(--color-ocean);
  transform: translateY(-50%) scale(1.06);
}

/* Portfolio Filter Transition States */
.project-card {
  transition: opacity 0.28s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.28s cubic-bezier(0.22, 1, 0.36, 1),
              box-shadow var(--transition-fast),
              border-color var(--transition-fast);
}

.project-card.filter-anim-hide {
  opacity: 0;
  transform: scale(0.96);
  pointer-events: none;
}

.project-card.filter-anim-hidden {
  display: none !important;
}

.project-card.filter-anim-show {
  opacity: 1;
  transform: scale(1);
  pointer-events: auto;
}

/* Stat Numerals & Anti-Shift Layout */
.stat-number-wrap {
  font-variant-numeric: tabular-nums;
  min-width: 135px;
}
"""

# Insert animation_rules right before @media (prefers-reduced-motion
idx = css.find('@media (prefers-reduced-motion')
if idx != -1:
    css = css[:idx] + animation_rules + "\n" + css[idx:]
    print("Inserted animation rules before prefers-reduced-motion")
else:
    css = css + "\n" + animation_rules

# 3. Update @media (prefers-reduced-motion: reduce)
old_reduced = """@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  .ticker-track {
    animation: none !important;
  }
}"""

new_reduced = """@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  
  html.js-reveal-ready .reveal-on-scroll,
  html.js-reveal-ready .stagger-grid > *,
  html.js-reveal-ready .process-layout-track > .process-card-step,
  html.js-reveal-ready .process-layout-track::before,
  .hero-copy *,
  .hero-visual-card,
  .hero-img-frame,
  .blueprint-line-accent,
  .page-intro-header * {
    opacity: 1 !important;
    transform: none !important;
    transition: none !important;
    animation: none !important;
  }
  
  .ticker-track {
    animation: none !important;
    transform: none !important;
  }
}"""

if old_reduced in css:
    css = css.replace(old_reduced, new_reduced)
    print("Updated prefers-reduced-motion in style.css")
else:
    print("Warning: old_reduced not matched")

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Saved updated style.css")
