import sys
sys.path.insert(0,"/root/.claude/plugins/synced/2b8aee35-9d28-40a6-854a-7b6ba85d9b62_2da7b384-bcc5-4438-9bf3-a00f30aff9dc/news-video-studio/skills/news-video/scripts")
from thumb_overlay import *
A="/root/.claude/projects/-home-claude-capitol-globe-media-/edfb4afb-5a5c-5f43-a6f2-fff9c775da7a/tool-results/mcp-vidIQ-blob-1797444213664-6qz2oz.jpg"
W,H=1920,1080
img=fit_canvas(Image.open(A).convert("RGB"),W,H).convert("RGBA")
shade(img,"bottom",SHADES["black"]); tag(img,"CONGRESS",80,60,58)
headline(img,"HIS OWN SIDE|SAID NO","SAID NO",(80,640,1240,1030),2)
seal(img,160,(W-200,34))
img.convert("RGB").save("out/2026-12-16 horizontal johnson defense bill thumb 16x9 v2.jpg",quality=93)
# phone simulation with the duration badge seen in the owner's screenshot
d=ImageDraw.Draw(img); d.rectangle([int(W*.775),int(H*.74),int(W*.95),int(H*.90)],fill=(0,0,0,170)); d.text((int(W*.795),int(H*.755)),"8:00",font=font(125),fill=(255,255,255,255))
img.convert("RGB").resize((960,540)).save("/tmp/q/sim.jpg")
