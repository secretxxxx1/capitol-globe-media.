# Re-render with captions 170 px lower so they clear the photo headlines.
import sys,runpy
from engine import captions
_w=captions.write_ass
class P:
    def __init__(s,L): s.__dict__['L']=L
    def __getattr__(s,k):
        v=getattr(s.L,k); return v+170 if k=='cap_bottom' else v
captions.write_ass=lambda words,path,L,**k:_w(words,path,P(L),**k)
sys.argv=['engine']+sys.argv[1:]; runpy.run_module('engine',run_name='__main__')
