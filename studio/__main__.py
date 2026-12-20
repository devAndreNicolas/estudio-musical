import argparse,json,math,shutil,subprocess as sp,sys,re
from pathlib import Path
from contextlib import contextmanager
from PIL import Image,ImageDraw,ImageOps
from . import rig,visual

ROOT=Path(__file__).resolve().parents[1]
FOLDERS=['audio','letra','usar/imagens','usar/videos','usar/fontes','referencias/anatomia',
         'referencias/estilo','referencias/movimento','roteiro','saidas','qa']
def save(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))
def probe(f):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries',
       'stream=codec_type,codec_name,width,height,duration,avg_frame_rate:format=duration','-of','json',str(f)]))
def duration(p):
    return float(p['format']['duration'])
def call(*args):
    sp.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y',*map(str,args)],check=True)
def asset(p,s,folder):
    q=(p/s).resolve()
    if not q.is_relative_to((p/folder).resolve()) or not q.is_file():
        raise ValueError(f'Confira o arquivo {s} dentro de {folder}')
    return q

def new(p,demo):
    p.mkdir(parents=True,exist_ok=False)
    for name in FOLDERS:(p/name).mkdir(parents=True)
    shutil.copy(ROOT/'studio/visual.py',p/'visual.py')
    shutil.copy(ROOT/'docs/brief.md',p/'roteiro/brief.md')
    (p/'letra/letra.txt').write_text('' if not demo else 'O sol dobra a esquina\nE a rua dança',encoding='utf8')
    cfg=dict(title=p.name,artist='',audio='audio/master.wav',font='',bpm=100 if demo else None,
        beat_zero=0,lyrics=True,scenes=[],cues=[])
    if demo:
        call('-f','lavfi','-i','sine=f=330:d=4.8:r=48000','-af',
             'volume=0.4,afade=t=in:d=0.1,afade=t=out:st=4.3:d=0.5',p/cfg['audio'])
        cfg['cues']=[dict(start=.15,end=2.36,text='O sol dobra\na esquina',words=[.15,.6,1.2,1.6,1.8]),
                     dict(start=2.4,end=4.7,text='E a rua dança',words=[2.4,2.68,3,3.6])]
    save(p/'projeto.json',cfg)
    print(p)
def scan(p):
    inventory=[]
    for name in FOLDERS[:-3]:
        for f in sorted((p/name).glob('*')):
            if not f.is_file():continue
            item={'file':f.relative_to(p).as_posix(),'bytes':f.stat().st_size}
            if f.suffix.lower() not in ('.ttf','.otf','.txt','.md','.svg'):
                try:item.update(probe(f))
                except sp.CalledProcessError:item['erro']='ffprobe'
            inventory.append(item)
    save(p/'qa/inventario.json',inventory)
    print(json.dumps(inventory,ensure_ascii=False,indent=2))
def validate(c,total):
    if not math.isfinite(total) or total<=0:raise ValueError('Duração inválida')
    if c['bpm'] is not None and not 0<c['bpm']<1000:raise ValueError('Defina bpm após ouvir a faixa')
    if c['lyrics'] and not c['cues']:raise ValueError('Faltam tempos da letra em cues')
    for group in ['scenes','cues']:
        last=0
        for row in c[group]:
            a,b=row['start'],row['end']
            if not last<=a<b<=total+.001:raise ValueError(f'Confira intervalo ou sobreposição em {row}')
            last=b
            if group=='scenes':
                if row.get('in',0)<0 or not 0<=row.get('focus',.5)<=1:raise ValueError(row)
                continue
            text=row['text']
            words=row.get('words',[])
            if not text.strip() or (words and (len(words)!=len(text.split()) or
                any(not a<=x<b for x in words) or words!=sorted(words))):
                raise ValueError(f'Confira texto e ataques das palavras em {row}')
def stamp(t):
    s,m=divmod(round(t*1000),1000)
    return f'{s//3600:02}:{s//60%60:02}:{s%60:02},{m:03}'
def srt(c,start,end):
    blocks=[]
    for r in c['cues']:
        a,b=max(start,r['start']),min(end,r['end'])
        if a<b:blocks.append(f'{len(blocks)+1}\n{stamp(a-start)} --> {stamp(b-start)}\n'+r['text']+'\n')
    return '\n'.join(blocks)
@contextmanager
def source(p,scene,size,offset,fps):
    w,h=size
    if not scene:
        yield lambda:None
    elif scene['file'].startswith('usar/imagens/'):
        f=asset(p,scene['file'],'usar/imagens')
        with Image.open(f) as im:
            pic=ImageOps.fit(ImageOps.exif_transpose(im).convert('RGBA'),size,
                centering=(scene.get('focus',.5),.5))
        yield lambda:pic
    else:
        f=asset(p,scene['file'],'usar/videos')
        focus=scene.get('focus',.5)
        vf=f'fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}:(iw-ow)*{focus}:(ih-oh)/2,setsar=1'
        proc=sp.Popen(['ffmpeg','-v','error','-nostdin','-ss',str(offset+scene.get('in',0)),
           '-i',str(f),'-an','-vf',vf,'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE,stderr=sp.DEVNULL)
        def frame():
            raw=proc.stdout.read(w*h*3)
            if len(raw)!=w*h*3:raise ValueError(f'Vídeo curto ou ilegível em {f}. Confira in e duração.')
            return Image.frombytes('RGB',size,raw)
        try:yield frame
        finally:
            proc.stdout.close()
            if proc.poll() is None:proc.terminate()
            proc.wait()

def render(p,opt):
    from contextlib import ExitStack
    import importlib.util
    spec=importlib.util.spec_from_file_location('studio.project_visual',p/'visual.py')
    visual=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(visual)
    cfg=read(p/'projeto.json')
    master=asset(p,cfg['audio'],'audio')
    info=probe(master)
    total=duration(info)
    if not any(x['codec_type']=='audio' for x in info['streams']):raise ValueError('Master sem áudio')
    validate(cfg,total)
    font=str(asset(p,cfg['font'],'usar/fontes')) if cfg['font'] else None
    start=opt.start
    end=total if opt.end is None else opt.end
    if not 0<=start<end<=total+.001:raise ValueError('Corte fora da música')
    size=(1080,1920) if opt.final else (360,640)
    if opt.wide:size=size[::-1]
    fps=30
    dest=p/'saidas'/opt.name
    if dest.with_suffix('.mp4').exists():raise ValueError('Escolha outro nome de versão com --name')
    tmp=dest.with_suffix('.tmp.mp4')
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%size,'-r','30',
         '-i','pipe:0','-ss',str(start),'-t',str(end-start),'-i',str(master),'-map','0:v','-map','1:a:0',
         '-c:v','libx264','-preset','veryfast','-threads','3','-crf','17','-pix_fmt','yuv420p',
         '-c:a','aac','-b:a','256k','-movflags','+faststart',str(tmp)]
    enc=sp.Popen(cmd,stdin=sp.PIPE)
    try:
        previous=object()
        with ExitStack() as stack:
            for i in range(math.ceil((end-start)*fps-1e-7)):
                t=start+i/fps
                beat=(t-cfg['beat_zero'])*(cfg['bpm'] or 0)/60
                scene=next((s for s in cfg['scenes'] if s['start']<=t<s['end']),None)
                if previous is not scene:
                    stack.close()
                    grab=stack.enter_context(source(p,scene,size,t-scene['start'] if scene else 0,fps))
                    previous=scene
                frame=grab()
                if frame is None or frame.mode=='RGBA':
                    im=visual.art(size,t,beat)
                    if frame is not None:im.paste(frame,(0,0),frame)
                else:im=frame
                if hasattr(visual,'compose'):
                    im=visual.compose(im,t,beat,scene,cfg)
                if cfg['lyrics']:
                    cue=next((s for s in cfg['cues'] if s['start']<=t<s['end']),None)
                    if cue:visual.caption(im,cue,t,beat,font)
                enc.stdin.write(im.tobytes())
    finally:
        enc.stdin.close()
        status=enc.wait()
    if status:raise RuntimeError('Falha ao codificar')
    check=probe(tmp)
    if abs(duration(check)-(end-start))>.08 or {s['codec_type'] for s in check['streams']}!={'video','audio'}:
        raise ValueError('Confira as faixas do MP4.')
    tmp.rename(dest.with_suffix('.mp4'))
    if cfg['lyrics']:dest.with_suffix('.srt').write_text(srt(cfg,start,end),encoding='utf8')
    save(dest.with_suffix('.json'),dict(config=cfg,start=start,end=end,probe=check))
    print(dest.with_suffix('.mp4'))

def qa(p,opt):
    f=p/'saidas'/(opt.name+'.mp4')
    meta=probe(f)
    length=duration(meta)
    call('-i',f,'-xerror','-f','null','-')
    q=p/'qa'/opt.name
    q.mkdir(exist_ok=True)
    save(q/'streams.json',meta)
    for tag,start,flt in [('geral',0,f'fps={12/length}'),('movimento',opt.start,'fps=30')]:
        call('-ss',start,'-i',f,'-vf',flt+',scale=256:256:force_original_aspect_ratio=decrease,pad=256:256:(ow-iw)/2:(oh-ih)/2,tile=4x3',
             '-frames:v',1,q/(tag+'.jpg'))
    call('-i',f,'-filter_complex','[0:a]showwavespic=s=1400x180:colors=orange','-frames:v',1,q/'onda.png')
    print(q)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['doctor','new','demo','scan','render','qa','rig'])
    ap.add_argument('project',nargs='?',default='teste')
    ap.add_argument('--name',default='v01')
    ap.add_argument('--wide',action='store_true')
    ap.add_argument('--final',action='store_true')
    ap.add_argument('--start',type=float,default=0)
    ap.add_argument('--end',type=float)
    opt=ap.parse_args()
    for key in (opt.project,opt.name):
        if not re.fullmatch(r'[a-zA-Z0-9_-]+',key):ap.error('Use letras simples, números, hífen ou sublinhado')
    p=ROOT/'projetos'/opt.project
    if opt.action=='doctor':
        for tool in ['ffmpeg','ffprobe']:print(sp.check_output([tool,'-version']).decode().splitlines()[0])
        assert b'libx264' in sp.check_output(['ffmpeg','-v','error','-encoders'])
        print(sys.version)
    elif opt.action in ['new','demo']:new(p,opt.action=='demo')
    elif opt.action=='scan':scan(p)
    elif opt.action=='rig':rig.sheet(p/'qa/apoios.png')
    elif opt.action=='qa':qa(p,opt)
    else:render(p,opt)
if __name__=='__main__':main()
