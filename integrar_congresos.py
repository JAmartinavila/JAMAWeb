from pathlib import Path
import sys

# Run this script from inside the JAMAWeb repository root.
base = Path(__file__).resolve().parent
site = Path.cwd()
if not (site/'Outreach.qmd').exists():
    print('ERROR: Please copy this script and conferences_section.html into the root of your JAMAWeb folder, then run it there.')
    sys.exit(1)
original = site/'Outreach.qmd'
src = original.read_text(encoding='utf-8-sig')
if 'id="outreach-conferences"' in src:
    print('Conference contributions already present; no changes made.')
    sys.exit(0)

anchor = '<a href="#outreach-events">Outreach &amp; public events ↓</a>'
section_anchor = '<section class="outreach-related section-width" aria-labelledby="outreach-related-heading">'
if anchor not in src or section_anchor not in src or src.count('```') != 2:
    print('ERROR: Outreach.qmd has an unexpected structure. No changes were made.')
    sys.exit(1)
section_path = site/'conferences_section.html'
if not section_path.exists():
    print('ERROR: conferences_section.html not found next to the script.')
    sys.exit(1)
section = section_path.read_text(encoding='utf-8')
updated = src.replace(anchor, anchor+'\n      <a href="#outreach-conferences">Conference contributions ↓</a>',1)
updated = updated.replace(section_anchor, section+'\n'+section_anchor,1)
backup = site/'Outreach.before-conferences.bak'
if backup.exists():
    print('ERROR: Backup file already exists. Please move it before running again.')
    sys.exit(1)
backup.write_text(src,encoding='utf-8')
original.write_text(updated,encoding='utf-8')
print('SUCCESS: Outreach.qmd now includes 11 conference contributions and a jump link.')
print('Backup:', backup)
print('Next: git commit and push. The backup file need not be committed.')
