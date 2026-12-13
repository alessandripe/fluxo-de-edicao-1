"""Tira o fundo do mascote quadro a quadro (funciona mesmo com camisa verde).

Uso: python3 recortar_mascote.py <video.mp4> <saida.webm> [--painel x0,x1]
Saída: WebM VP9 com transparência (alpha), leve (~2 MB por 10 s), mesmo fps do original.
Para ler um WebM com alpha no ffmpeg, ponha "-c:v libvpx-vp9" ANTES do "-i" (senão o alpha some).
Modelo: rembg 'isnet-anime' (feito para desenho). ~1 s por quadro na CPU.
Armadilha: chroma key comum apaga a camisa xadrez verde. Não usar chromakey.
"""
import sys, os, glob, subprocess, tempfile, json
from rembg import remove, new_session
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
info = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate","-of","json",src]))["streams"][0]
w, h, fps = info["width"], info["height"], info["r_frame_rate"]
vf = []
if w > h:
    # Vídeo horizontal do Veo: o mascote fica num painel nítido no meio, com cópias
    # borradas dos lados. O painel NÃO é 9:16 (na Parte 4 era ~592 de 1280). Achar as
    # bordas pela nitidez de cada coluna, em alguns quadros, e cortar com margem de 8 px.
    import numpy as np
    soma = np.zeros(w)
    for t in (2, 5, 8):
        raw = subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",src,"-frames:v","1","-f","rawvideo","-pix_fmt","gray","-"])
        g = np.frombuffer(raw, np.uint8).reshape(h, w).astype(float)
        soma += np.convolve(np.abs(np.diff(g, axis=0)).mean(axis=0), np.ones(15)/15, "same")
    # a emenda entre o painel e o lado borrado é a coluna mais "lisa" nessas faixas
    a, b = int(w*0.20), int(w*0.36); esq = a + int(np.argmin(soma[a:b])) + 8
    a, b = int(w*0.64), int(w*0.80); dir_ = a + int(np.argmin(soma[a:b])) - 8
    if len(sys.argv) > 3:                 # ou à mão: --painel x0,x1
        esq, dir_ = map(int, sys.argv[-1].split(","))
    cw = (dir_ - esq) // 2 * 2
    print(f"painel do mascote: x={esq}..{esq+cw}")
    vf = [f"crop={cw}:{h}:{esq}:0"]
tmp = tempfile.mkdtemp()
os.makedirs(f"{tmp}/in"); os.makedirs(f"{tmp}/out")
subprocess.run(["ffmpeg","-v","error","-i",src]+(["-vf",",".join(vf)] if vf else [])+[f"{tmp}/in/%05d.png"],check=True)
s = new_session("isnet-anime")
fr = sorted(glob.glob(f"{tmp}/in/*.png"))
for i, f in enumerate(fr):
    remove(Image.open(f), session=s).save(f"{tmp}/out/"+os.path.basename(f))
    if i % 24 == 0: print(f"{i}/{len(fr)}", flush=True)
subprocess.run(["ffmpeg","-v","error","-y","-framerate",fps,"-i",f"{tmp}/out/%05d.png","-i",src,"-map","0:v","-map","1:a?",
                "-vf",("format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='alpha(X,Y)*min(1,min(X,W-1-X)/30)'," if vf else "")+"format=yuva420p","-c:v","libvpx-vp9","-b:v","0","-crf","24","-row-mt","1","-auto-alt-ref","0","-c:a","libopus",out],check=True)
print("ok", out)
# Vídeo horizontal: as laterais do painel ganham um esmaecido de 30 px, porque o braço
# do mascote às vezes encosta na borda do quadro do Veo e ficaria um corte seco.
