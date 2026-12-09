import os
import glob
import re

def update_html_file(filepath, is_subdirectory=False):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Ensure brand link has clean accessible aria-label
    content = re.sub(
        r'aria-label="Parametric Labs\s*[^\"]*Home"',
        'aria-label="Parametric Labs &mdash; Home"',
        content
    )

    # 2. Add Skip-to-content link if not present
    if 'class="skip-to-content"' not in content:
        # Insert after <body>
        body_pos = content.find('<body>')
        if body_pos != -1:
            skip_link = '\n  <!-- Accessible Skip Link -->\n  <a href="#main-content" class="skip-to-content">Skip to content</a>\n'
            content = content[:body_pos + 6] + skip_link + content[body_pos + 6:]

    # 3. Add <main id="main-content"> and </main> if not present
    if 'id="main-content"' not in content:
        # Find closing tag of header </header>
        header_end = content.find('</header>')
        footer_start = content.find('<footer class="site-footer">')
        if header_end != -1 and footer_start != -1:
            after_header = header_end + len('</header>')
            content = (
                content[:after_header]
                + '\n\n  <!-- Main Content Landmark -->\n  <main id="main-content">'
                + content[after_header:footer_start]
                + '</main>\n\n  '
                + content[footer_start:]
            )

    # 4. Add aria-status polite region if not present
    if 'id="aria-status"' not in content:
        script_pos = content.rfind('<script')
        if script_pos != -1:
            aria_div = '\n  <div id="aria-status" class="sr-only" aria-live="polite" aria-atomic="true"></div>\n\n  '
            content = content[:script_pos] + aria_div + content[script_pos:]

    # 5. For contact pages, inject form error spans if missing
    if 'contact' in filepath:
        # Check fullName
        if 'id="fullName-error"' not in content:
            # Add aria-describedby and error span
            content = re.sub(
                r'(<input[^>]*id="fullName"[^>]*?)>',
                r'\1 aria-describedby="fullName-error">\n              <span id="fullName-error" class="form-error-msg" role="alert"></span>',
                content
            )
        # Check email
        if 'id="email-error"' not in content:
            content = re.sub(
                r'(<input[^>]*id="email"[^>]*?)>',
                r'\1 aria-describedby="email-error">\n                <span id="email-error" class="form-error-msg" role="alert"></span>',
                content
            )
        # Check serviceSelect
        if 'id="service-error"' not in content:
            content = re.sub(
                r'(</select>)',
                r'\1\n              <span id="service-error" class="form-error-msg" role="alert"></span>',
                content
            )
            content = re.sub(
                r'(<select[^>]*id="serviceSelect"[^>]*?)>',
                r'\1 aria-describedby="service-error">',
                content
            )
        # Check projectBrief
        if 'id="projectBrief-error"' not in content:
            content = re.sub(
                r'(</textarea>)',
                r'\1\n              <span id="projectBrief-error" class="form-error-msg" role="alert"></span>',
                content
            )
            content = re.sub(
                r'(<textarea[^>]*id="projectBrief"[^>]*?)>',
                r'\1 aria-describedby="projectBrief-error">',
                content
            )
        # Check fileUpload
        if 'id="file-error"' not in content:
            content = re.sub(
                r'(<div class="file-chips-container"[^>]*></div>)',
                r'\1\n              <span id="file-error" class="form-error-msg" role="alert"></span>',
                content
            )

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filepath}")

# Process all html files
for html_file in glob.glob('**/*.html', recursive=True):
    is_sub = '\\' in html_file or '/' in html_file
    update_html_file(html_file, is_sub)

