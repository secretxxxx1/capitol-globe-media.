import subprocess,numpy as np,json,os
end=json.load(open(os.path.expanduser('~/.cache/cgn-map/events.json')))['end']
p=subprocess.Popen(["ffmpeg","-v","error","-i","out/video_9x16.mp4","-vf","scale=360:640:flags=area","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
i=0;bad=[]
while True:
    b=p.stdout.read(230400)
    if len(b)<230400: break
    x=np.frombuffer(b,np.uint8).reshape(640,360).astype(int)
    if i/30<end-.25 and (x[555:592,162:198].mean()<70 or x[66:76,181:220].mean()<110): bad.append(i)
    i+=1
print(dict(frames=i,expected=3087,bad_frames=len(bad),first=bad[:5],end=end))
