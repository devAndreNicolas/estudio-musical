import unittest,tempfile,math
from pathlib import Path
from types import SimpleNamespace
from studio import rig
from studio.__main__ import new,render,save,read,call,probe,srt,validate,asset,qa

class Studio(unittest.TestCase):
    def test_lengths(self):
        for i in range(67):
            hip,legs=rig.pose(i/30)
            for k,p in legs:
                self.assertAlmostEqual(math.dist(hip,k),138)
                self.assertAlmostEqual(math.dist(k,p),136)
        self.assertEqual(rig.pose(.91),rig.pose(1.32))
    def test_bad_joint(self):
        with self.assertRaises(ValueError):rig.joint((0,0),(400,100),30,20)
    def test_subtitles(self):
        c={'cues':[dict(text='é',start=1,end=3)]}
        self.assertIn('00:00:00,000 --> 00:00:01,000',srt(c,2,4))
    def test_timing(self):
        c=dict(cues=[dict(start=0,end=2,text='a b',words=[1])],lyrics=True,scenes=[],bpm=None)
        with self.assertRaises(ValueError):validate(c,4)
        c['cues'][0]['words']=[0,.5]
        c['cues']*=2
        with self.assertRaises(ValueError):validate(c,4)
    def test_media(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'nova'
            new(p,True)
            Image.new('RGBA',(200,300),(255,0,0,210)).save(p/'usar/imagens/foto 1.png')
            call('-f','lavfi','-i','testsrc2=s=320x240:d=2:r=24',p/'usar/videos/take.mp4')
            c=read(p/'projeto.json')
            c['scenes']=[dict(file='usar/imagens/foto 1.png',start=0,end=.5),
                         dict(file='usar/videos/take.mp4',start=.5,end=1.5,**{'in':.25})]
            save(p/'projeto.json',c)
            with self.assertRaises(ValueError):asset(p,'audio/master.wav','usar/videos')
            o=SimpleNamespace(name='v1',wide=False,final=False,start=0,end=1.8)
            render(p,o)
            qa(p,o)
            self.assertTrue((p/'qa/v1/movimento.jpg').exists())
            self.assertTrue((p/'saidas/v1.srt').exists())
            with self.assertRaises(ValueError):render(p,o)
            c.update(lyrics=False,cues=[])
            save(p/'projeto.json',c)
            o.name='v2';o.wide=True;o.start=.2
            render(p,o)
            self.assertFalse((p/'saidas/v2.srt').exists())
            self.assertEqual(probe(p/'saidas/v2.mp4')['streams'][0]['width'],640)
