with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update brand-strip-section
old_brand_strip = """    <section class="brand-strip-section" aria-label="Brand Philosophy">
      <div class="ticker-track">
        <div class="ticker-item-group">
          <span class="ticker-word">DESIGN <span class="ticker-divider">/</span></span>
          <span class="ticker-word">ENGINEER <span class="ticker-divider">/</span></span>
          <span class="ticker-word">BUILD <span class="ticker-divider">/</span></span>
          <span class="ticker-word">CREATE <span class="ticker-divider">/</span></span>
          <span class="ticker-word">TOGETHER <span class="ticker-divider">/</span></span>
        </div>
        <div class="ticker-item-group" aria-hidden="true">
          <span class="ticker-word">DESIGN <span class="ticker-divider">/</span></span>
          <span class="ticker-word">ENGINEER <span class="ticker-divider">/</span></span>
          <span class="ticker-word">BUILD <span class="ticker-divider">/</span></span>
          <span class="ticker-word">CREATE <span class="ticker-divider">/</span></span>
          <span class="ticker-word">TOGETHER <span class="ticker-divider">/</span></span>
        </div>
      </div>
    </section>"""

new_brand_strip = """    <section class="brand-strip-section" aria-label="Brand Philosophy">
      <div class="ticker-track" id="ticker-track">
        <div class="ticker-item-group">
          <span class="ticker-word">DESIGN <span class="ticker-divider">/</span></span>
          <span class="ticker-word">ENGINEER <span class="ticker-divider">/</span></span>
          <span class="ticker-word">BUILD <span class="ticker-divider">/</span></span>
          <span class="ticker-word">CREATE <span class="ticker-divider">/</span></span>
          <span class="ticker-word">TOGETHER <span class="ticker-divider">/</span></span>
        </div>
        <div class="ticker-item-group" aria-hidden="true">
          <span class="ticker-word">DESIGN <span class="ticker-divider">/</span></span>
          <span class="ticker-word">ENGINEER <span class="ticker-divider">/</span></span>
          <span class="ticker-word">BUILD <span class="ticker-divider">/</span></span>
          <span class="ticker-word">CREATE <span class="ticker-divider">/</span></span>
          <span class="ticker-word">TOGETHER <span class="ticker-divider">/</span></span>
        </div>
        <div class="ticker-item-group" aria-hidden="true">
          <span class="ticker-word">DESIGN <span class="ticker-divider">/</span></span>
          <span class="ticker-word">ENGINEER <span class="ticker-divider">/</span></span>
          <span class="ticker-word">BUILD <span class="ticker-divider">/</span></span>
          <span class="ticker-word">CREATE <span class="ticker-divider">/</span></span>
          <span class="ticker-word">TOGETHER <span class="ticker-divider">/</span></span>
        </div>
      </div>
      <button type="button" class="ticker-pause-btn" id="ticker-pause-btn" aria-label="Pause brand ticker" aria-pressed="false" title="Pause ticker animation">
        <svg class="icon-pause" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="4" width="4" height="16"></rect><rect x="14" y="4" width="4" height="16"></rect></svg>
        <svg class="icon-play" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" style="display:none;"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg>
      </button>
    </section>"""

if old_brand_strip in html:
    html = html.replace(old_brand_strip, new_brand_strip)
    print("Updated brand-strip in index.html")
else:
    print("Warning: old_brand_strip not found")

# 2. Update stats banner for screen reader clarity and instant fallback values
old_stats = """        <div class="stats-card-light" id="stats-banner">
          <div class="fictional-notice-pill" style="align-self: flex-start; margin-bottom: 0.5rem;">
            <span>Illustrative demo statistics</span>
          </div>

          <div class="stat-row">
            <div class="stat-number-wrap">
              <span class="stat-counter" data-target="240">0</span>
              <span class="stat-suffix">+</span>
            </div>
            <span class="stat-label">Delivered Projects Across Australia</span>
          </div>

          <div class="stat-row">
            <div class="stat-number-wrap">
              <span class="stat-counter" data-target="99.4" data-decimals="1">0</span>
              <span class="stat-suffix">%</span>
            </div>
            <span class="stat-label">First-Pass Design Approval Rate</span>
          </div>

          <div class="stat-row">
            <div class="stat-number-wrap">
              <span class="stat-counter" data-target="48">0</span>
              <span class="stat-suffix">hr</span>
            </div>
            <span class="stat-label">Rapid Concept Turnaround Sprint</span>
          </div>
        </div>"""

new_stats = """        <div class="stats-card-light reveal-on-scroll" id="stats-banner">
          <div class="fictional-notice-pill" style="align-self: flex-start; margin-bottom: 0.5rem;">
            <span>Illustrative demo statistics</span>
          </div>

          <div class="stat-row">
            <div class="stat-number-wrap" aria-label="240+ Delivered Projects Across Australia">
              <span class="stat-counter" data-target="240" aria-hidden="true">240</span>
              <span class="stat-suffix" aria-hidden="true">+</span>
            </div>
            <span class="stat-label">Delivered Projects Across Australia</span>
          </div>

          <div class="stat-row">
            <div class="stat-number-wrap" aria-label="99.4% First-Pass Design Approval Rate">
              <span class="stat-counter" data-target="99.4" data-decimals="1" aria-hidden="true">99.4</span>
              <span class="stat-suffix" aria-hidden="true">%</span>
            </div>
            <span class="stat-label">First-Pass Design Approval Rate</span>
          </div>

          <div class="stat-row">
            <div class="stat-number-wrap" aria-label="48 hour Rapid Concept Turnaround Sprint">
              <span class="stat-counter" data-target="48" aria-hidden="true">48</span>
              <span class="stat-suffix" aria-hidden="true">hr</span>
            </div>
            <span class="stat-label">Rapid Concept Turnaround Sprint</span>
          </div>
        </div>"""

if old_stats in html:
    html = html.replace(old_stats, new_stats)
    print("Updated stats in index.html")
else:
    print("Warning: old_stats not found")

# 3. Add reveal-on-scroll and blueprint lines to sections
# Services preview grid
html = html.replace('class="services-preview-grid"', 'class="services-preview-grid stagger-grid reveal-on-scroll"')
# Featured work grid
html = html.replace('class="featured-work-grid"', 'class="featured-work-grid stagger-grid reveal-on-scroll"')
# Process layout track
html = html.replace('<div class="process-layout-track">', '<div class="process-layout-track reveal-on-scroll">')

# Testimonials grid
html = html.replace(
    'style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.75rem; margin-top: 1.5rem;"',
    'class="stagger-grid reveal-on-scroll" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.75rem; margin-top: 1.5rem;"'
)

# Why split grid left column
html = html.replace(
    '<div class="container why-split-grid">\n        <div>',
    '<div class="container why-split-grid">\n        <div class="reveal-on-scroll">'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved updated index.html")
