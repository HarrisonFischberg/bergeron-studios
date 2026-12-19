"""Local timing and scene-edit tools. No network calls."""
import argparse
import csv
import json
import subprocess
from fractions import Fraction
from pathlib import Path

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def timeline(path, fps, *, allow_empty=False):
    require(fps > 0, "FPS must be positive")
    scenes, shots, cursor, last = {}, set(), 0, None
    with open(path, newline='') as source:
        rows = csv.DictReader(source)
        expected = "scene shot start_s duration_s action camera lens_mm lighting".split()
        require(rows.fieldnames == expected, "Invalid shot list header")
        for row in rows:
            require(None not in row and all(v and v.strip() for v in row.values()), f"Incomplete row {row}")
            scene, shot = row['scene'], row['shot']
            start, length = [Fraction(row[k])*fps for k in ('start_s','duration_s')]
            require(start == cursor and length > 0 and length.denominator == 1, f"Check timing at {shot}, expected start frame {cursor} and whole frames")
            require((scene, shot) not in shots and (scene == last or scene not in scenes), "Duplicate shot or split scene")
            shots.add((scene, shot))
            last = scene
            cursor += int(length)
            scenes[scene] = (scenes.get(scene, (int(start),))[0], cursor)
            print(scene, shot, int(length), 'frames')
    if not scenes and allow_empty:
        print('Awaiting shot list')
        return scenes, cursor
    require(scenes, 'Awaiting shot list')
    print(cursor, 'frames total', float(cursor/fps), 'seconds')
    return scenes, cursor

def probe(path):
    streams = json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',path]))['streams']
    video = next(s for s in streams if s['codec_type']=='video')
    return (video['width'],video['height'],Fraction(video['avg_frame_rate'])), int(video['nb_read_frames']), any(s['codec_type']=='audio' for s in streams)

def replace(args):
    fmt, total, audio = probe(args.original)
    fps = fmt[2]
    scenes, expected = timeline(args.list, fps)
    require(args.scene in scenes and total == expected, 'Unknown scene or draft length mismatch')
    start, end = scenes[args.scene]
    other, count, sound = probe(args.correction)
    require(other == fmt and count == end-start, 'Correction format or frame count mismatch')
    require(audio or not sound, 'Cannot insert sound into a silent draft')
    filters, videos, tracks = [], '', ''
    for i,(src,a,b) in enumerate([(0,0,start),(1,0,count),(0,end,total)]):
        if a == b:
            continue
        filters.append(f'[{src}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,setsar=1[v{i}]')
        videos += f'[v{i}]'
        if audio and sound:
            filters.append(f'[{src}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=start={float(a/fps)}:end={float(b/fps)},asetpts=PTS-STARTPTS[a{i}]')
            tracks += f'[a{i}]'
    n = videos.count('[')
    filters.append(f'{videos}concat=n={n}:v=1:a=0[v]')
    if tracks:
        filters.append(f'{tracks}concat=n={n}:v=0:a=1[a]')
    cmd = ['ffmpeg','-v','error','-n','-i',args.original,'-i',args.correction,'-filter_complex',';'.join(filters),'-map','[v]','-c:v','libx264','-crf','16','-pix_fmt','yuv420p']
    if audio:
        cmd += ['-map','[a]' if tracks else '0:a:0','-c:a','aac' if tracks else 'copy']
    subprocess.run(cmd+[args.output],check=True)
    require(probe(args.output)==(fmt,total,audio), 'Output verification failed')

parser = argparse.ArgumentParser()
commands = parser.add_subparsers(required=True)
for name in ('check','replace'):
    sub = commands.add_parser(name)
    sub.add_argument('--list',default=Path(__file__).with_name('shots.csv'))
    if name == 'check':
        sub.add_argument('--fps',type=Fraction,default=Fraction(24))
        sub.set_defaults(run=lambda args: timeline(args.list, args.fps, allow_empty=True))
    else:
        for key in ('scene','original','correction','output'):
            sub.add_argument(key)
        sub.set_defaults(run=replace)
args = parser.parse_args()
args.run(args)
