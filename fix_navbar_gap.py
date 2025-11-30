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

# New dynamic spacing script
dynamic_script = '''<script>
  // Dynamic Navbar Spacing - Eliminates black gap
  (function(){
    const NAV_SELECTORS = ['.framer-eumtsr-container','header','nav','.navbar','.site-header'];
    const CONTENT_SELECTORS = ['body','main','.framer-page','.page-wrapper'];

    function findElement(list){
      for(const s of list){
        const el = document.querySelector(s);
        if(el) return el;
      }
      return null;
    }

    const nav = findElement(NAV_SELECTORS);
    const content = findElement(CONTENT_SELECTORS) || document.body;

    function applySpacing(){
      if(!nav || !content) return;
      // Ensure navbar is fixed
      nav.style.position = 'fixed';
      nav.style.top = '0';
      nav.style.left = '0';
      nav.style.width = '100%';
      nav.style.zIndex = '9999';
      nav.style.transform = 'none';
      nav.style.opacity = '1';
      
      // Compute actual navbar height and apply as padding
      const navHeight = Math.ceil(nav.getBoundingClientRect().height) || 0;
      content.style.paddingTop = navHeight + 'px';
      
      // Ensure content background matches site to avoid visible gap
      if(!content.style.background || content.style.background === ''){
        content.style.background = '#0F1126';
      }
    }

    // Run on load, resize, and after delays for Framer hydration
    window.addEventListener('load', applySpacing);
    window.addEventListener('resize', applySpacing);
    setTimeout(applySpacing, 100);
    setTimeout(applySpacing, 300);
    setTimeout(applySpacing, 1000);
    
    // Re-run on navigation
    window.addEventListener('popstate', applySpacing);
    window.addEventListener('hashchange', applySpacing);
  })();
</script>'''

fixed_count = 0
errors = []

for page in pages:
    filepath = os.path.join(base_dir, page)
    
    if not os.path.exists(filepath):
        print(f"✗ Not found: {page}")
        continue
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove static padding from CSS
        content = re.sub(
            r'body\s*\{\s*padding-top:\s*90px\s*!important;\s*\}',
            'body { padding-top: 0 !important; }',
            content,
            flags=re.IGNORECASE
        )
        
        # Remove static padding from JavaScript
        content = re.sub(
            r"document\.body\.style\.paddingTop\s*=\s*['\"]90px['\"];",
            "// Padding now handled by dynamic spacing script",
            content
        )
        
        # Replace the old navbar fix script with dynamic version
        # Find and replace the window.navbarFix script
        pattern = r'window\.navbarFix\s*=\s*window\.navbarFix\s*\|\|\s*\(function\(\)\s*\{[^}]*function\s+applyNavbarFix\(\)[^}]*\}[^}]*\}\)\(\);'
        
        if re.search(pattern, content, re.DOTALL):
            content = re.sub(pattern, dynamic_script.strip(), content, flags=re.DOTALL)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"✓ Fixed: {page}")
            fixed_count += 1
        else:
            # If pattern not found, just remove static padding
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"⚠ Partial fix (no navbarFix script found): {page}")
            fixed_count += 1
            
    except Exception as e:
        print(f"✗ Error in {page}: {str(e)}")
        errors.append(f"{page}: {str(e)}")

print(f"\n{'='*50}")
print(f"Summary:")
print(f"  ✓ Fixed: {fixed_count}")
print(f"  ✗ Errors: {len(errors)}")
if errors:
    print(f"\nErrors:")
    for err in errors:
        print(f"  - {err}")
print(f"{'='*50}")
