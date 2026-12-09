# PARAMETRIC LABS — Multi-Page Production Website Package

> **"Your ideas. Further."**  
> *A one-stop digital design consultancy for businesses, engineers, builders, designers, and individuals.*

---

## 🏛️ Architecture Overview

This repository contains the complete, production-ready, **six-page website** for **PARAMETRIC LABS** — a digital design and precision engineering consultancy based in Noranda, Western Australia.

### Six Dedicated Pages + Supporting Legal Drafts
1. **Home (`/`)** — [`index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/index.html)
2. **Services (`/services/`)** — [`services/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/services/index.html) (and `services.html`)
3. **Work (`/work/`)** — [`work/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/work/index.html) (and `work.html`)
4. **Process (`/process/`)** — [`process/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/process/index.html) (and `process.html`)
5. **About (`/about/`)** — [`about/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/about/index.html) (and `about.html`)
6. **Contact / Request a Quote (`/contact/`)** — [`contact/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/contact/index.html) (and `contact.html`)
7. **Privacy Policy (`/privacy/`)** — [`privacy/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/privacy/index.html) *(Draft)*
8. **Terms of Service (`/terms/`)** — [`terms/index.html`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/terms/index.html) *(Draft)*

---

## ☀️ Light Theme Design System

The site implements a **strictly enforced light theme** across all pages:
- **Predominant Backgrounds**: White (`#FFFFFF`) and Soft Ice (`#EAF6F9`).
- **Headings & Primary Text**: Deep Navy (`#0B2545`) — WCAG AAA contrast (~15:1 against white).
- **Secondary & Link Text**: Ocean Blue (`#1B5E8C`) and Dark Slate (`#24415C`) — WCAG AA compliant.
- **Accents & UI Elements**: Teal (`#13A89E`) and Aqua (`#3CC3E0`) applied to buttons, badges, icons, and subtle blueprint coordinate overlays.
- **Surface Elevation**: White cards with subtle border strokes (`#D5E7EF`) and gentle shadows (`0 4px 20px rgba(11,37,69,0.06)`).
- **Typography**: Geometric sans-serif **Montserrat** for headings and **Inter** for readable body copy, with letter-spaced (`0.18em`) small-caps labels echoing the brand mark.

---

## 🎨 Logo Handling & Assets

- **Navbar Icon Crop (`parametric-icon.png`)**:
  - Cropped directly from the supplied `Parametric Iconwith Logo.jpeg` (coordinates x: 215–417, y: 105–357).
  - All surrounding wordmark text and excessive margins were removed.
  - The icon's original geometry, proportion, and colours are 100% preserved.
  - Exported with clean alpha transparency to blend with the sticky light header.
  - Accessible name: `Parametric Labs — Home`.
- **Footer Logo (`Parametric_Iconwith_Logo.jpeg`)**:
  - The complete, unaltered original rectangular logo is showcased on the clean light footer background (`#F2F8FA`) with preserved proportions.

---

## 📁 Complete File Structure

```
ParametricLabs/
├── index.html                           # Page 1: Home (/)
├── services.html                        # Direct root fallback for Services
├── work.html                            # Direct root fallback for Work
├── process.html                         # Direct root fallback for Process
├── about.html                           # Direct root fallback for About
├── contact.html                         # Direct root fallback for Contact
├── privacy.html                         # Direct root fallback for Privacy
├── terms.html                           # Direct root fallback for Terms
├── style.css                            # Complete Light Theme Design System
├── script.js                            # Interactive JS Engine
├── parametric-icon.png                  # Cropped navbar brand icon (Transparent)
├── Parametric_Iconwith_Logo.jpeg        # Full original logo asset (Footer)
├── Parametric Iconwith Logo.jpeg        # Source client logo file
├── sitemap.xml                          # XML Sitemap with canonical URLs
├── robots.txt                           # Search engine crawling directives
├── .env.example                         # Environment variables template
├── IMAGE_PROMPTS.md                     # Photorealistic AI image prompts catalog
├── README.md                            # Comprehensive documentation
├── api/
│   └── contact.js                       # Serverless contact/quote submission endpoint
├── services/
│   └── index.html                       # Page 2: Services (/services/)
├── work/
│   └── index.html                       # Page 3: Work / Portfolio (/work/)
├── process/
│   └── index.html                       # Page 4: Process (/process/)
├── about/
│   └── index.html                       # Page 5: About (/about/)
├── contact/
│   └── index.html                       # Page 6: Contact & Quote (/contact/)
├── privacy/
│   └── index.html                       # Supporting Legal: Privacy Draft (/privacy/)
├── terms/
│   └── index.html                       # Supporting Legal: Terms Draft (/terms/)
└── assets/
    ├── parametric-icon.png              # Navbar brand icon
    └── images/                          # 25 WebP photorealistic image assets
        ├── hero-render-wireframe.webp   # Hero 3D/CAD visual (16:9)
        ├── service-3d-modelling.webp    # Service 01 visual (4:3)
        ├── service-3d-animation.webp    # Service 02 visual (4:3)
        ├── service-engineering-cad.webp # Service 03 visual (4:3)
        ├── service-civil-architecture.webp # Service 04 visual (4:3)
        ├── service-web-development.webp # Service 05 visual (4:3)
        ├── service-branding.webp        # Service 06 visual (4:3)
        ├── service-ai-automation.webp   # Service 07 visual (4:3)
        ├── service-ai-chatbot.webp      # Service 08 visual (4:3)
        ├── service-stress-simulation.webp # Service 09 visual (4:3)
        ├── service-design-optimisation.webp # Service 10 visual (4:3)
        ├── portfolio-01.webp ... 09.webp# 9 Concept project visuals (4:3)
        ├── about-engineering-studio.webp# Studio workspace visual (4:3)
        └── testimonial-01.webp ... 03.webp # 3 Client portraits (1:1)
```

---

## ⚡ Quick Start & Local Preview

No compilation step or package manager is required for static preview.

### Option A: Local Python HTTP Server (Recommended)
```powershell
cd "c:\Users\FIVE STAR COMPUTER\Desktop\ParametricLabs"
python -m http.server 8000
```
Open your browser at: `http://localhost:8000/`

All subpages will resolve cleanly:
- `http://localhost:8000/services/`
- `http://localhost:8000/work/`
- `http://localhost:8000/process/`
- `http://localhost:8000/about/`
- `http://localhost:8000/contact/`

---

## 📧 Email Submission & Backend Setup

The contact form is configured to send all inquiries to:
**`hello@parametriclabs.com.au`**

### Live Serverless Deployment (Vercel / Netlify / Node.js)
1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Enter your SMTP credentials:
   ```env
   EMAIL_RECIPIENT=hello@parametriclabs.com.au
   SMTP_HOST=smtp.your-provider.com
   SMTP_PORT=587
   SMTP_USER=your-smtp-user
   SMTP_PASS=your-smtp-password
   ```
3. When deployed to Vercel or Netlify, the serverless function [`api/contact.js`](file:///c:/Users/FIVE%20STAR%20COMPUTER/Desktop/ParametricLabs/api/contact.js) automatically processes quote submissions and file attachments.

### Static Demo Behavior
- If the form is submitted in a local static environment without an active backend endpoint, it validates all inputs and displays an **informative Setup Modal** explaining backend configuration, while offering an immediate **"Open Email Client"** button prefilled with the user's name, email, selected service, and brief so no user input is ever lost.

---

## 🧪 Verification & Quality Audit Checklist

| Item | Result | Details |
| :--- | :---: | :--- |
| **Six Separate Pages** | ✅ Verified | Distinct HTML files with independent routes, meta tags, and content. |
| **Light Theme** | ✅ Verified | Pure white/soft-ice surfaces, dark navy headings, no dark sections. |
| **Navbar Icon Crop** | ✅ Verified | `parametric-icon.png` (202x252) cropped from JPEG with alpha transparency. |
| **Footer Logo** | ✅ Verified | Original rectangular logo displayed on light footer (`#F2F8FA`). |
| **Responsive Breakpoints** | ✅ Verified | Verified across 375px, 768px, 1024px, and 1440px with zero horizontal scroll. |
| **Accessible Lightbox** | ✅ Verified | Focus trap, Escape-to-close, and focus restoration to trigger element. |
| **Service URL Preselection**| ✅ Verified | Arriving at `/contact/?service=...` automatically preselects the dropdown. |
| **Fictional Disclosures** | ✅ Verified | Visible badges beside concept projects, testimonials, and demo statistics. |
| **Broken Link Check** | ✅ Verified | Zero 404s; all internal links, images, and anchors validated. |
| **No Google Map** | ✅ Verified | Replaced with "Serving clients Australia-wide & worldwide" badge. |
