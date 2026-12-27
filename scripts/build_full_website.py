import os
import json

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Clean inline SVGs (100% vector, zero emojis - Brand Royal Navy #233E85 and Brand Vibrant Magenta #ED1D7F)
SVG_CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ED1D7F" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><polyline points="20 6 9 17 4 12"></polyline></svg>'
SVG_PHONE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>'
SVG_WHATSAPP = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" style="flex-shrink:0;"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91C2.13 13.66 2.59 15.36 3.45 16.86L2.05 22L7.3 20.62C8.75 21.41 10.38 21.83 12.04 21.83C17.5 21.83 21.95 17.38 21.95 11.92C21.95 9.27 20.92 6.78 19.05 4.91C17.18 3.03 14.69 2 12.04 2M12.05 3.67C14.25 3.67 16.31 4.53 17.87 6.09C19.42 7.65 20.28 9.72 20.28 11.92C20.28 16.46 16.58 20.15 12.04 20.15C10.56 20.15 9.11 19.76 7.85 19.01L7.55 18.83L4.43 19.65L5.26 16.61L5.06 16.29C4.24 14.99 3.81 13.47 3.81 11.91C3.81 7.37 7.5 3.67 12.05 3.67M9.53 7.32C9.36 7.32 9.09 7.38 8.86 7.63C8.63 7.88 7.98 8.49 7.98 9.73C7.98 10.97 8.88 12.17 9.01 12.34C9.14 12.51 10.77 15.02 13.27 16.1C13.86 16.36 14.33 16.51 14.68 16.62C15.28 16.82 15.82 16.79 16.26 16.72C16.75 16.65 17.76 16.11 17.97 15.52C18.18 14.93 18.18 14.43 18.11 14.32C18.05 14.21 17.88 14.15 17.62 14.02C17.37 13.89 16.13 13.28 15.9 13.2C15.68 13.11 15.51 13.07 15.34 13.32C15.17 13.57 14.69 14.15 14.55 14.32C14.4 14.48 14.26 14.51 14.01 14.38C13.75 14.25 12.93 13.99 11.96 13.12C11.2 12.44 10.69 11.61 10.54 11.36C10.4 11.11 10.53 10.97 10.66 10.84C10.77 10.73 10.91 10.54 11.05 10.38C11.19 10.21 11.23 10.09 11.32 9.92C11.41 9.75 11.36 9.61 11.3 9.48C11.23 9.36 10.72 8.1 10.51 7.59C10.3 7.09 10.09 7.16 9.93 7.15C9.79 7.14 9.62 7.32 9.53 7.32Z"/></svg>'
SVG_STAR = '<svg width="15" height="15" viewBox="0 0 24 24" fill="#D69E2E" style="flex-shrink:0;"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>'
SVG_MAP_PIN = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>'
SVG_MAIL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>'
SVG_SHIELD = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><polyline points="9 12 11 14 15 10"></polyline></svg>'
SVG_SPINE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><circle cx="12" cy="4" r="2"></circle><circle cx="12" cy="9" r="2"></circle><circle cx="12" cy="14" r="2"></circle><circle cx="12" cy="19" r="2"></circle><path d="M8 9h8M7 14h10M9 19h6"></path></svg>'
SVG_ACTIVITY = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>'
SVG_LASER = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>'
SVG_CROSSHAIR = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><circle cx="12" cy="12" r="10"></circle><line x1="22" y1="12" x2="18" y2="12"></line><line x1="6" y1="12" x2="2" y2="12"></line><line x1="12" y1="6" x2="12" y2="2"></line><line x1="12" y1="22" x2="12" y2="18"></line></svg>'
SVG_HOME = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>'
SVG_HEART = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>'
SVG_CALENDAR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>'
SVG_CHEVRON = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" style="flex-shrink:0;"><polyline points="6 9 12 15 18 9"></polyline></svg>'
SVG_ARROW_RIGHT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>'
SVG_AWARD = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><circle cx="12" cy="8" r="7"></circle><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"></polyline></svg>'
SVG_CLOCK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>'
SVG_WAVE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M2 12h2a2 2 0 0 0 2-2 2 2 0 0 1 2-2 2 2 0 0 1 2 2v8a2 2 0 0 0 2 2 2 2 0 0 0 2-2v-4a2 2 0 0 1 2-2 2 2 0 0 1 2 2v2a2 2 0 0 0 2 2h2"></path></svg>'
SVG_ZAP = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>'
SVG_NEEDLE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><line x1="2" y1="22" x2="16" y2="8"></line><path d="M14 6l4 4-2 2-4-4 2-2z"></path><path d="M18 2l4 4-2 2-4-4 2-2z"></path></svg>'
SVG_LAYERS = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>'
SVG_SPEECH = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path><line x1="8" y1="9" x2="16" y2="9"></line><line x1="8" y1="13" x2="13" y2="13"></line></svg>'


def get_global_head(title, desc, asset_prefix):
    return f"""<!DOCTYPE html>
<html data-wf-domain="rajansphysio.com" lang="en">
<head>
  <meta charset="utf-8"/>
  <title>{title}</title>
  <meta content="{desc}" name="description"/>
  <meta content="{title}" property="og:title"/>
  <meta content="width=device-width, initial-scale=1, maximum-scale=5" name="viewport"/>
  <link href="{asset_prefix}css/dreamlab.webflow.css" rel="stylesheet" type="text/css"/>
  <link href="{asset_prefix}css/clinic-custom.css" rel="stylesheet" type="text/css"/>
  <link href="{asset_prefix}images/clinic_favicon.png" rel="shortcut icon" type="image/png"/>
  <link href="{asset_prefix}images/clinic_logo.png" rel="apple-touch-icon"/>
</head>
<body>"""


def get_global_nav(depth_prefix, active_item):
    home_act = "w--current" if active_item == "home" else ""
    about_act = "w--current" if active_item == "about" else ""
    services_act = "w--current" if active_item == "services" else ""
    faq_act = "w--current" if active_item == "faq" else ""
    checker_act = "w--current" if active_item == "checker" else ""
    contact_act = "w--current" if active_item == "contact" else ""

    home_link = depth_prefix if depth_prefix else "./"
    if not home_link.endswith(('/', 'index.html')):
        home_link = home_link + "index.html" if home_link else "./index.html"

    return f"""  <header>
    <div data-animation="default" data-collapse="medium" data-duration="400" data-easing="ease" data-easing2="ease" role="banner" class="navbar w-nav">
      <div class="container container--navbar w-container" style="display:flex; justify-content:space-between; align-items:center; padding-top:8px; padding-bottom:8px;">
        
        <!-- OFFICIAL CLINIC LOGO & BRAND -->
        <a href="{home_link}" title="Rajan's Physiotherapy &amp; Pain Relief Centre" class="brand w-nav-brand" style="text-decoration:none; display:flex; align-items:center; gap:10px;">
          <img src="{depth_prefix}assets/images/clinic_logo.png" alt="Rajan's Physiotherapy &amp; Pain Relief Centre Logo" style="height:44px; width:44px; object-fit:contain; border-radius:50%; display:block; flex-shrink:0;">
          <div style="display:flex; flex-direction:column;">
            <span style="font-family:'Recoleta',Georgia,serif; font-size:17px; font-weight:700; color:#233E85; line-height:1.15;">Rajan's Physiotherapy</span>
            <span style="font-size:10px; letter-spacing:0.8px; color:#ED1D7F; text-transform:uppercase; font-weight:700;">&amp; Pain Relief Centre &bull; Est. 2009</span>
          </div>
        </a>

        <!-- NAV LINKS (Cleanly controlled via CSS for Desktop & Mobile) -->
        <nav role="navigation" class="nav-menu w-nav-menu">
          <a href="{home_link}" class="nav__link w-nav-link {home_act}">Home</a>
          <a href="{depth_prefix}about.html" class="nav__link w-nav-link {about_act}">About Us</a>
          
          <!-- SERVICES DROPDOWN -->
          <div data-delay="0" data-hover="true" class="w-dropdown">
            <div class="nav__link w-dropdown-toggle {services_act}" style="cursor:pointer; display:flex; align-items:center; gap:4px; padding:16px 12px;">
              <span>Services</span>
              {SVG_CHEVRON}
            </div>
            <nav class="w-dropdown-list">
              <a href="{depth_prefix}dorn-spinal-therapy.html" class="w-dropdown-link">{SVG_SPINE} Dorn Spinal Alignment</a>
              <a href="{depth_prefix}laser-therapy.html" class="w-dropdown-link">{SVG_LASER} Advanced Laser Therapy</a>
              <a href="{depth_prefix}shockwave-therapy.html" class="w-dropdown-link">{SVG_WAVE} Radial Shockwave (ESWT)</a>
              <a href="{depth_prefix}dry-needling.html" class="w-dropdown-link">{SVG_NEEDLE} Dry Needling (CDNT USA)</a>
              <a href="{depth_prefix}tecar-therapy.html" class="w-dropdown-link">{SVG_ZAP} TECAR Radiofrequency</a>
              <a href="{depth_prefix}cupping-iastm.html" class="w-dropdown-link">{SVG_LAYERS} Cupping &amp; IASTM</a>
              <a href="{depth_prefix}electrotherapy.html" class="w-dropdown-link">{SVG_ACTIVITY} Electrotherapy &amp; Ultrasound</a>
              <a href="{depth_prefix}sports-rehabilitation.html" class="w-dropdown-link">{SVG_AWARD} Sports Injury Rehab</a>
              <a href="{depth_prefix}firefly-speech-language-therapy.html" class="w-dropdown-link">{SVG_SPEECH} Firefly Speech &amp; Language Therapy</a>
            </nav>
          </div>

          <a href="{depth_prefix}faq.html" class="nav__link w-nav-link {faq_act}">FAQ</a>
          <a href="{depth_prefix}free-assessment.html" class="nav__link w-nav-link {checker_act}">Pain Checker</a>
          <a href="{depth_prefix}contact.html" class="nav__link w-nav-link {contact_act}">Contact</a>
          <a href="tel:9042612895" class="button w-button nav-btn" style="background:#233E85; color:#FFFFFF; padding:9px 18px; font-size:13.5px; display:inline-flex; align-items:center; gap:8px;">
            {SVG_PHONE} <span>90426 12895</span>
          </a>
        </nav>

        <!-- HAMBURGER BUTTON -->
        <div class="menu-button w-nav-button" aria-label="Toggle navigation" role="button" tabindex="0">
          <svg class="hamburger-icon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#233E85" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display:block; flex-shrink:0;">
            <line x1="4" y1="7" x2="20" y2="7"></line>
            <line x1="4" y1="12" x2="20" y2="12"></line>
            <line x1="4" y1="17" x2="20" y2="17"></line>
          </svg>
        </div>
      </div>
    </div>
  </header>"""


def get_global_footer(depth_prefix):
    home_link = depth_prefix if depth_prefix else "./"
    if not home_link.endswith(('/', 'index.html')):
        home_link = home_link + "index.html" if home_link else "./index.html"

    return f"""  <!-- STREAMLINED CLINICAL FOOTER (OPTIMIZED, BALANCED & FLAT) -->
  <footer class="footer" style="padding:56px 0 24px 0; background:#FFFFFF; border-top:1px solid #DCE5F5;">
    <div class="container w-container">
      
      <!-- 3 BALANCED COLUMNS (CLEAN MOBILE STACK) -->
      <div class="footer__grid" style="display:grid; grid-template-columns: 1.35fr 1fr 1fr; gap:44px; margin-bottom:40px;">
        
        <!-- COL 1: CLINIC BRAND & DIRECT WHATSAPP -->
        <div>
          <div style="display:flex; align-items:center; gap:12px; margin-bottom:14px;">
            <img src="{depth_prefix}assets/images/clinic_logo.png" alt="Rajan's Physiotherapy Logo" style="height:52px; width:52px; object-fit:contain; border-radius:50%; display:block; flex-shrink:0;">
            <div>
              <div style="font-family:'Recoleta',Georgia,serif; font-size:18px; font-weight:700; color:#233E85; line-height:1.15;">Rajan's Physiotherapy</div>
              <div style="font-size:10.5px; font-weight:700; color:#ED1D7F; text-transform:uppercase; letter-spacing:0.8px;">&amp; Pain Relief Centre &bull; Est. 2009</div>
            </div>
          </div>
          <p style="font-size:14px; line-height:1.6; color:#4A5568; margin-bottom:16px; max-width:320px;">
            Evidence-informed non-invasive spinal alignment, high-power laser therapy, shockwave &amp; sports pain rehabilitation in Chromepet, Chennai.
          </p>
          <a href="https://wa.me/919042612895?text=Hello%20Dr.%20Prabhu%2C%20I%20would%20like%20to%20book%20an%20appointment" target="_blank" rel="noopener" class="btn-whatsapp" style="display:inline-flex; align-items:center; gap:8px; background:#25D366; color:#FFFFFF; padding:10px 20px; border-radius:30px; font-size:13.5px; font-weight:600; text-decoration:none; box-shadow:none !important; border:none;">
            {SVG_WHATSAPP} Book via WhatsApp
          </a>
        </div>

        <!-- COL 2: QUICK NAVIGATION (ESSENTIAL LINKS ONLY) -->
        <div>
          <div style="font-size:12px; font-weight:700; color:#ED1D7F; text-transform:uppercase; letter-spacing:1px; margin-bottom:14px;">Quick Navigation</div>
          <ul style="list-style:none; padding:0; margin:0; line-height:2.0; font-size:14px;">
            <li><a href="{home_link}" class="footer-link">Home</a></li>
            <li><a href="{depth_prefix}about.html" class="footer-link">About Doctors &amp; Team</a></li>
            <li><a href="{depth_prefix}dorn-spinal-therapy.html" class="footer-link">Dorn Spinal Alignment</a></li>
            <li><a href="{depth_prefix}laser-therapy.html" class="footer-link">Advanced Laser Therapy</a></li>
            <li><a href="{depth_prefix}sports-rehabilitation.html" class="footer-link">Sports Injury Rehab</a></li>
            <li><a href="{depth_prefix}firefly-speech-language-therapy.html" class="footer-link">Firefly Speech &amp; Language Therapy</a></li>
            <li><a href="{depth_prefix}faq.html" class="footer-link">Patient FAQs</a></li>
            <li><a href="{depth_prefix}free-assessment.html" class="footer-link">Free Pain Checker</a></li>
          </ul>
        </div>

        <!-- COL 3: VISIT CLINIC & CONTACT -->
        <div>
          <div style="font-size:12px; font-weight:700; color:#ED1D7F; text-transform:uppercase; letter-spacing:1px; margin-bottom:14px;">Visit &amp; Contact</div>
          <p style="font-size:14px; line-height:1.55; color:#4A5568; margin-bottom:10px;">
            No: 9, 1st Cross Street, Nagappa Nagar,<br>Chrompet, Chennai 600044
          </p>
          <p style="font-size:14px; line-height:1.55; color:#4A5568; margin-bottom:10px;">
            <strong>Phone:</strong> <a href="tel:9042612895" style="color:#233E85; font-weight:700; text-decoration:none;">+91 90426 12895</a>
          </p>
          <p style="font-size:14px; line-height:1.55; color:#4A5568; margin-bottom:12px;">
            <strong>Timings:</strong> Mon&ndash;Fri: 9:30 AM &ndash; 8:00 PM<br>
            Sat: 9:00 AM &ndash; 5:00 PM &bull; Sun: Holiday
          </p>
          <a href="{depth_prefix}contact.html" style="font-size:13px; font-weight:700; color:#233E85; text-decoration:none; display:inline-flex; align-items:center; gap:6px;">
            View Map &amp; Directions &rarr;
          </a>
        </div>

      </div>

      <!-- SUB-FOOTER BOTTOM BAR (COPYRIGHT & BOLDLABS ATTRIBUTION) -->
      <div class="footer-subbar" style="border-top:1px solid #DCE5F5; padding-top:18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; font-size:13px; color:#718096;">
        <div>&copy; 2009 &ndash; 2026 Rajan's Physiotherapy &amp; Pain Relief Centre. All rights reserved.</div>
        <div>
          Designed &amp; Developed by <a href="https://goboldlabs.com" target="_blank" rel="noopener" class="boldlabs-credit">Boldlabs</a>
        </div>
      </div>

    </div>
  </footer>

  <script src="{depth_prefix}assets/js/jquery.min.js" type="text/javascript"></script>
  <script src="{depth_prefix}assets/js/webflow.js" type="text/javascript"></script>
  <script src="{depth_prefix}assets/js/clinic-dynamic.js" type="text/javascript"></script>
</body>
</html>"""


def get_cta_section(depth_prefix):
    return f"""    <!-- CLINICAL CTA SECTION -->
    <section class="section" style="background:#233E85; color:#FFFFFF; padding:68px 0; text-align:center;">
      <div class="container w-container" style="max-width:820px;">
        <div style="display:inline-flex; align-items:center; gap:8px; background:rgba(237,29,127,0.2); color:#FFFFFF; border:1px solid rgba(237,29,127,0.45); padding:6px 16px; border-radius:30px; font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:16px;">
          {SVG_SHIELD} 17 Years of Clinical Excellence in Chennai
        </div>
        <h2 style="font-family:'Recoleta',Georgia,serif; font-size:clamp(28px, 3.6vw, 42px); line-height:1.2 !important; color:#FFFFFF !important; margin-bottom:14px;">
          Take the first step toward lasting, root-cause pain relief.
        </h2>
        <p style="font-size:15.5px; line-height:1.6 !important; color:#EEF3FA !important; margin-bottom:28px; max-width:640px; margin-left:auto; margin-right:auto;">
          Don't wait for pain to disrupt your work, sleep, or daily mobility. Consult Dr. Prabhu Rajan, PT and our clinical physiotherapy team at our Chrompet clinic today.
        </p>
        <div style="display:flex; justify-content:center; gap:14px; flex-wrap:wrap;">
          <a href="https://wa.me/919042612895?text=Hello%20Dr.%20Prabhu%2C%20I%20would%20like%20to%20book%20a%20consultation" target="_blank" class="btn-whatsapp" style="padding:13px 26px; font-size:14.5px;">
            {SVG_WHATSAPP} Book via WhatsApp (+91 90426 12895)
          </a>
          <a href="tel:9042612895" class="btn-secondary" style="background:#FFFFFF; color:#233E85 !important; border-color:#FFFFFF; padding:13px 26px; font-size:14.5px;">
            {SVG_PHONE} Call Clinic Directly
          </a>
        </div>
      </div>
    </section>"""


print("Global template components ready.")
