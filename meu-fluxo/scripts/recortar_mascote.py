"""Tira o fundo do mascote quadro a quadro (funciona mesmo com camisa verde).

Uso: python3 recortar_mascote.py <video.mp4> <saida.webm>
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
if w > h:  # horizontal: recorta a faixa 9:16 do centro, com margem para tirar a borda borrada
    cw = int(h*9/16) - 20  # margem: tira a borda borrada das laterais
    vf = [f"crop={cw}:{h}:{(w-cw)//2}:0"]
tmp = tempfile.mkdtemp()
os.makedirs(f"{tmp}/in"); os.makedirs(f"{tmp}/out")
subprocess.run(["ffmpeg","-v","error","-i",src]+(["-vf",",".join(vf)] if vf else [])+[f"{tmp}/in/%05d.png"],check=True)
s = new_session("isnet-anime")
fr = sorted(glob.glob(f"{tmp}/in/*.png"))
for i, f in enumerate(fr):
    remove(Image.open(f), session=s).save(f"{tmp}/out/"+os.path.basename(f))
    if i % 24 == 0: print(f"{i}/{len(fr)}", flush=True)
subprocess.run(["ffmpeg","-v","error","-y","-framerate",fps,"-i",f"{tmp}/out/%05d.png","-i",src,"-map","0:v","-map","1:a?",
                "-vf","format=yuva420p","-c:v","libvpx-vp9","-b:v","0","-crf","24","-row-mt","1","-auto-alt-ref","0","-c:a","libopus",out],check=True)
print("ok", out)
