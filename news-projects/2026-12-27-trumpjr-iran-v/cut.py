from PIL import Image
from rembg import remove,new_session
s=new_session("isnet-general-use")
for n in (1,2):
    o=remove(Image.open(f"media/img_0{n}.jpg").convert("RGB"),session=s)
    o=o.crop(o.getchannel("A").point(lambda v:255 if v>20 else 0).getbbox()); o.save(f"media/cut_0{n}.webp","WEBP",quality=92); print(o.size)
