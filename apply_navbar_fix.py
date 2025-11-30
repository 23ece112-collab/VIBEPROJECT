import os
import re

# Base directory
base_dir = r"C:/Users/hp/Downloads/AIFYIWEBSITE - 1.2"

# List of all page.html files
pages = [
    "page.html",
    "about/page.html",
    "blog/page.html",
    "contact/page.html",
    "coursedemo/page.html",
    "privacy-page/page.html",
    "terms-of-use/page.html",
    "blog/5-must-have-ai-tools-to-streamline-your-business/page.html",
    "blog/ai-vs-manual-work-which-one-saves-more-time-money/page.html",
    "blog/how-ai-is-transforming-workflow-automation-for-businesses/page.html",
    "blog/the-future-of-ai-automation-how-it-s-changing-business-operations/page.html",
    "cdn-cgi/l/email-protection/page.html"
]

# The navbar fix to insert
navbar_fix = '''
<style>
  /* Universal Navbar Fix */
  .framer-eumtsr-container {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    z-index: 9999 !important;
    transform: none !important;
    opacity: 1 !important;
  }
  
  body {
    padding-top: 90px !important;
  }
</style>

<script>
  // Global Navbar Fix - Persistent across Framer hydration
  window.navbarFix = window.navbarFix || (function() {
    function applyNavbarFix() {
      const navbar = document.querySelector('.framer-eumtsr-container');
      if (navbar) {
        navbar.style.position = 'fixed';
        navbar.style.top = '0';
        navbar.style.left = '0';
        navbar.style.width = '100%';
        navbar.style.zIndex = '9999';
        navbar.style.transform = 'none';
        navbar.style.opacity = '1';
      }
      document.body.style.paddingTop = '90px';
    }

    const observer = new MutationObserver(() => applyNavbarFix());
    observer.observe(document.body, { 
      childList: true, 
      subtree: true,
      attributes: true,
      attributeFilter: ['style', 'class']
    });

    applyNavbarFix();
    setTimeout(applyNavbarFix, 100);
    setTimeout(applyNavbarFix, 500);
    setTimeout(applyNavbarFix, 1000);

    window.addEventListener('popstate', applyNavbarFix);
    window.addEventListener('hashchange', applyNavbarFix);

    return { applyNavbarFix };
  })();
</script>
'''

fixed_count = 0
already_fixed = 0
not_found = 0

for page in pages:
    filepath = os.path.join(base_dir, page)
    
    if not os.path.exists(filepath):
        print(f"✗ Not found: {page}")
        not_found += 1
        continue
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already has the navbar fix
    if "Universal Navbar Fix" in content:
        print(f"⊘ Already fixed: {page}")
        already_fixed += 1
        continue
    
    # Find the last </body> tag and insert before it
    if '</body>' in content:
        # Insert the navbar fix before the last </body>
        content = content.replace('</body>', navbar_fix + '\n</body>', 1)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ Fixed: {page}")
        fixed_count += 1
    else:
        print(f"⚠ No </body> tag found in: {page}")

print(f"\n{'='*50}")
print(f"Summary:")
print(f"  ✓ Fixed: {fixed_count}")
print(f"  ⊘ Already fixed: {already_fixed}")
print(f"  ✗ Not found: {not_found}")
print(f"{'='*50}")
