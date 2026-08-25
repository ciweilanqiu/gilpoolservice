# -*- coding: utf-8 -*-
import os, shutil
import core, build1, build2
SRC_JPG = "/mnt/user-data/uploads/72d12a20-981d-11f1-807c-432868560423__1_.jpg"

if os.path.isdir("dist"):
    shutil.rmtree("dist")
os.makedirs("dist/assets/css", exist_ok=True)
os.makedirs("dist/assets/js", exist_ok=True)
os.makedirs("dist/assets/img", exist_ok=True)

build1.home()
build1.services_hub()
build1.service_pages()
build2.area_pages()
build2.about()
build2.faq_page()
build2.contact()
build2.blog()
build2.thank_you()
build2.privacy()
build2.notfound()
build2.machine_files()

shutil.copy("src/site.css", "dist/assets/css/site.css")
shutil.copy("src/site.js", "dist/assets/js/site.js")

# ---- assets
import logo
logo.build()
shutil.copy(SRC_JPG, "dist/assets/img/gil-pool-service-logo-original.jpg")

with open("dist/CNAME", "w") as f:
    f.write("gilpoolservice.com\n")

print("pages:", len(core.PAGES))
