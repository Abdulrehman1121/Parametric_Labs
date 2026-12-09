import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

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

html = re.sub(r'\s*<section class="brand-strip-section".*?</section>', "\n" + new_brand_strip, html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated brand-strip in index.html via regex")
