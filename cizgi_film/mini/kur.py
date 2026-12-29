"""python3 mini/kur.py FILM : 102 cizim (2'ser kare) + ses -> mini/FILM.mp4 1080x1920 24 fps"""
import sys, os, glob, subprocess; F = sys.argv[1]; M = f'/tmp/claude-0/s/634759156093/scratchpad/mini/{F}'
sys.argv = ['x', M+'/exr', f'mini/{F}.py', 'video', f'mini/{F}.mp4']; sys.path.insert(0, '.')
import son; from multiprocessing import Pool
P = sorted(p for p in glob.glob(M+'/exr/[0-9]*.exr')); assert len(P) == 102, len(P)
subprocess.run(['python3', f'mini/ses_{F}.py', M+'/ses.wav'], check=True); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', M+'/ses.wav', '-af', 'aresample=192000,alimiter=limit=0.62:level=false:attack=2:release=60,aresample=48000', M+'/ses2.wav'], check=True)
ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '12', '-i', '-', '-i', M+'/ses2.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-r', '24', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'mini/{F}.mp4'], stdin=subprocess.PIPE)
with Pool(2) as q: [ff.stdin.write(x.tobytes()) for x in q.imap(son.tam, P, 2)]
ff.stdin.close(); assert ff.wait() == 0; print('FILM TAMAM', F)
