import os
import shutil
import re

# Resolve base_dir relative to the script location
base_dir = os.path.dirname(os.path.abspath(__file__))
website_dir = os.path.join(base_dir, "Website")
deploy_dir = os.path.join(base_dir, "netlify_deploy")

print("Building deployment folder...")

if os.path.exists(deploy_dir):
    shutil.rmtree(deploy_dir)

def ignore_files(dir, files):
    # Ignore python files, git, netlify, backups
    return [f for f in files if f.endswith(".py") or f in [".netlify", ".git", "UI_UX_Audit_Report.md", "Website_backup_20260224_140654"]]

shutil.copytree(website_dir, deploy_dir, ignore=ignore_files)
print(f"Copied Website to {deploy_dir}")

assets_dir = os.path.join(deploy_dir, "assets")
os.makedirs(assets_dir, exist_ok=True)

# Copy external directories that might be referenced
external_dirs = ["Terra", "H1 Deposito", "detalles constructivos", "detalles constructivos premium", "Boden"]
for d in external_dirs:
    src = os.path.join(base_dir, d)
    if os.path.exists(src):
        dst = os.path.join(assets_dir, d)
        shutil.copytree(src, dst)
        print(f"Copied exterior folder '{d}' to assets/")

# Update references in HTML/CSS
html_css_files = []
for root, _, files in os.walk(deploy_dir):
    # Skip assets dir from updating its own HTML/CSS files if any exists
    if "assets" in root.split(os.sep):
        continue
    for f in files:
        if f.endswith(".html") or f.endswith(".css"):
            html_css_files.append(os.path.join(root, f))

for file_path in html_css_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace ../ with assets/ strictly
    new_content = re.sub(r'\.\./', 'assets/', content)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated references in {os.path.basename(file_path)}")

print("\nSuccess! Deployment folder ready at:", deploy_dir)
print("You can now drag and drop the 'netlify_deploy' folder into Netlify to update the site.")
