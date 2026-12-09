from pathlib import Path
import sys
from xml.sax.saxutils import escape
base=sys.argv[1].rstrip("/")+"/"
p=Path(__file__).parent
urls=[base]+[base+x.name for x in sorted(p.glob("*.html")) if x.name!="index.html"]
(p/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join("<url><loc>"+escape(u)+"</loc></url>" for u in urls)+"</urlset>",encoding="utf-8")
