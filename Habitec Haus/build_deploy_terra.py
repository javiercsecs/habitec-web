import os
import shutil

base_dir = "/Users/javiercsecs/Documents/Habitec Haus 2/Habitec Haus"
website_dir = os.path.join(base_dir, "Website")
deploy_dir = os.path.join(base_dir, "netlify_deploy_terra")

print("Preparando carpeta de despliegue exclusiva para el Catálogo Terra...")

# Clean up existing deploy dir if any
if os.path.exists(deploy_dir):
    shutil.rmtree(deploy_dir)

os.makedirs(deploy_dir)

# Copy the catalog HTML file and rename to index.html so Netlify loads it directly
src_html = os.path.join(website_dir, "catalog-terra.html")
dst_html = os.path.join(deploy_dir, "index.html")
shutil.copy2(src_html, dst_html)
print(f"Copiado catalog-terra.html a {dst_html}")

# Create img directory and copy terra-catalog images
img_dir = os.path.join(deploy_dir, "img")
os.makedirs(img_dir, exist_ok=True)

src_terra_img = os.path.join(website_dir, "img", "terra-catalog")
dst_terra_img = os.path.join(img_dir, "terra-catalog")
if os.path.exists(src_terra_img):
    shutil.copytree(src_terra_img, dst_terra_img)
    print(f"Copiadas imágenes del catálogo a {dst_terra_img}")

print("\n¡Listo! Carpeta preparada en:", deploy_dir)
print("Arrastra la carpeta 'netlify_deploy_terra' a Netlify.")
