# Same engine render, but drops finished shots from memory (two workers ran out of RAM).
import sys, gc, ctypes, runpy
from engine import render as R, audio as A
trim = lambda: (gc.collect(), ctypes.CDLL("libc.so.6").malloc_trim(0))
last = {}
_init = R.Renderer.__init__
def init(self, *a, **k): _init(self, *a, **k); last['r'] = self
R.Renderer.__init__ = init
_mix = A.build_mix
def mix(*a, **k):
    o = _mix(*a, **k); c = last['r'].cam; c.shots = [(None,) + tuple(s[1:]) for s in c.shots]; trim(); return o
A.build_mix = mix
from engine import cam
_frame = cam.CamTimeline.frame
def frame(self, T):
    k = self.index_at(T)
    if getattr(self, '_k', None) != k:
        if getattr(self, '_k', None) is None:
            end = last['b']; hi = self.index_at(end)
            self.shots = [s if k <= i <= hi else (None,) + tuple(s[1:]) for i, s in enumerate(self.shots)]
        else:
            self.shots = [(None,) + tuple(s[1:]) if i < k else s for i, s in enumerate(self.shots)]
        self._k = k; trim()
    return _frame(self, T)
cam.CamTimeline.frame = frame
_enc = R._encode_range
def enc(args): last['b'] = args[5]; return _enc(args)
enc.__name__ = '_encode_range'; enc.__qualname__ = '_encode_range'; enc.__module__ = R.__name__
R._encode_range = enc
sys.argv = ['engine'] + sys.argv[1:]
import engine.__main__ as M
M.main()
