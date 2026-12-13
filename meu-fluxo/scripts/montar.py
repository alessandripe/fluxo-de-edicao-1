"""Monta o vídeo de produto (9:16, 720x1280, 24 fps) a partir de um plano JSON.

Uso: python3 montar.py <plano.json> <saida.mp4>

Plano (exemplo em ../exemplos/plano-cortina-led.json):
{
 "partes": [
  {"tipo":"cena", "arquivo":"parte1.mp4", "de":1.6, "ate":8.0},
  {"tipo":"produto", "clipes":[{"arquivo":"x.mp4","de":2,"dur":1.5}, ...],
   "textos":[{"texto":"R$ 27,99","de":1.6,"tamanho":86,"cor":"0xFFD23F","y":0.23}]},
  {"tipo":"mascote", "mascote":"parte3_alpha.mov", "de":1.1, "ate":8.6,
   "fundo":[{"arquivo":"y.mp4","de":16,"dur":7.5}], "posicao":"canto"|"centro", "altura":794, "sem_voz":false}
 ],
 cada parte pode ter "legendas":[{"de":0.3,"ate":1.25,"texto":"Ô SÔ,","y":0.47}, ...]
   com tempo RELATIVO ao início da parte já cortada (recomendado), ou
 "legendas":[...] no nível de cima, com tempo do vídeo final.
 "sfx": true   # whoosh nas trocas e "plim" 1,9 s depois do início do produto
}
Tempos das partes "cena"/"mascote" são do arquivo original (corta silêncio do Veo).
Clipes de produto: recorte 9:16 central (vídeo quadrado ou horizontal vira tela cheia).
Armadilhas: Veo sai 24 fps; Shopee 25 fps → tudo convertido para 24. Parte "produto"
não tem som próprio (o som do anúncio pode ter música com direito autoral).
"""
import sys, json, subprocess, tempfile, os
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
W, H, FPS = 720, 1280, 24
ENC = ["-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-ar","48000","-ac","2"]
FILL = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"
def run(a): subprocess.run(["ffmpeg","-v","error","-y"]+a, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
def esc(t): return t.replace("\\","\\\\").replace(":","\\:").replace("'","’").replace("%","\\%")
def draw(t, de, ate, y, tam=60, cor="white"):
    en = f"between(t,{de:.2f},{ate:.2f})" if ate else f"gte(t,{de:.2f})"
    return f"drawtext=fontfile={FONT}:text='{esc(t)}':fontsize={tam}:fontcolor={cor}:borderw={max(5,tam//10)}:bordercolor=black:x=(w-tw)/2:y=h*{y}:enable='{en}'"

def concat_clipes(clipes, out, tmp):
    ins, fl = [], []
    for i, c in enumerate(clipes):
        ins += ["-ss", str(c["de"]), "-t", str(c["dur"]), "-i", c["arquivo"]]
        fl.append(f"[{i}:v]{FILL}[v{i}]")
    fl.append("".join(f"[v{i}]" for i in range(len(clipes))) + f"concat=n={len(clipes)}:v=1:a=0,format=yuv420p[v]")
    run(ins + ["-filter_complex", ";".join(fl), "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "18", out])

plano = json.load(open(sys.argv[1])); saida = sys.argv[2]
tmp = tempfile.mkdtemp(); segs = []; inicios = []; t = 0.0
for i, p in enumerate(plano["partes"]):
    o = f"{tmp}/s{i}.mp4"
    if p["tipo"] == "cena":
        run(["-ss", str(p["de"]), "-to", str(p["ate"]), "-i", p["arquivo"], "-vf", FILL] + ENC + [o])
    elif p["tipo"] == "produto":
        v = f"{tmp}/pv{i}.mp4"; concat_clipes(p["clipes"], v, tmp)
        d = dur(v); vf = ",".join([draw(x["texto"], x.get("de",0), x.get("ate"), x.get("y",0.16), x.get("tamanho",58), x.get("cor","white")) for x in p.get("textos",[])]) or "null"
        run(["-i", v, "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo", "-vf", vf, "-map", "0:v", "-map", "1:a"] + ENC + ["-shortest", o])
    elif p["tipo"] == "mascote":
        d = p["ate"] - p["de"]; fundo = f"{tmp}/bg{i}.mp4"; concat_clipes(p["fundo"], fundo, tmp)
        alt = p.get("altura", 794)
        pos = "10:H-h+10" if p.get("posicao","canto") == "canto" else "(W-w)/2:H-h+10"
        run(["-i", fundo, *(["-c:v", "libvpx-vp9"] if p["mascote"].endswith(".webm") else []), "-ss", str(p["de"]), "-t", str(d), "-i", p["mascote"], *(["-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo"] if p.get("sem_voz") else []), "-filter_complex",
             f"[1:v]fps={FPS},scale=-2:{alt}[m];[0:v][m]overlay={pos}:format=auto,format=yuv420p[v]",
             "-map", "[v]", "-map", "2:a" if p.get("sem_voz") else "1:a"] + ENC + ["-shortest", o])
    inicios.append(t); t += dur(o); segs.append(o)
lst = f"{tmp}/l.txt"; open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
base = f"{tmp}/base.mp4"; run(["-f", "concat", "-safe", "0", "-i", lst] + ENC + [base])
legs = list(plano.get("legendas", []))  # tempo do vídeo final
for k, p in enumerate(plano["partes"]):     # ou relativas ao início da parte (mais seguro)
    for l in p.get("legendas", []):
        legs.append({**l, "de": l["de"] + inicios[k], "ate": l["ate"] + inicios[k]})
vf = ",".join(draw(l["texto"], l["de"], l["ate"], l.get("y", 0.47)) for l in legs) or "null"
# sons
aqui = os.path.dirname(os.path.abspath(__file__))
run(["-f","lavfi","-i","anoisesrc=d=0.6:c=pink:a=0.6","-af","bandpass=f=1200:w=900,afade=t=in:d=0.35,afade=t=out:st=0.35:d=0.25,volume=0.8","-ar","48000","-ac","2",f"{tmp}/whoosh.wav"])
run(["-f","lavfi","-i","sine=f=1568:d=0.8","-f","lavfi","-i","sine=f=2349:d=0.8","-filter_complex","[0][1]amix=inputs=2,afade=t=out:st=0:d=0.8,volume=0.5","-ar","48000","-ac","2",f"{tmp}/plim.wav"])
ev = []
if plano.get("sfx", True):
    ev += [(f"{tmp}/whoosh.wav", s - 0.3) for s in inicios[1:]]
    ev += [(f"{tmp}/plim.wav", inicios[k] + 1.9) for k, p in enumerate(plano["partes"]) if p["tipo"] == "produto"]
ins = ["-i", base]; fl = []
for k, (f, s) in enumerate(ev):
    ms = int(max(0, s) * 1000); ins += ["-i", f]; fl.append(f"[{k+1}]adelay={ms}|{ms}[e{k}]")
fl.append(f"[0:a]" + "".join(f"[e{k}]" for k in range(len(ev))) + f"amix=inputs={len(ev)+1}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
fl.append(f"[0:v]{vf}[v]")
run(ins + ["-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", saida])
print("ok", saida, f"{dur(saida):.1f}s", "inicios das partes:", [round(x, 2) for x in inicios])
