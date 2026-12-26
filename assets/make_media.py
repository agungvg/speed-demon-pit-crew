#!/usr/bin/env python3
"""Original logo (PNG+SVG) and 12s demo video for Speed Demon Pit Crew.
Drawn from scratch with PIL; no organizer artwork. PNG, never JPG."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
INK, PAPER, RED, AMBER, TEAL = (12,13,16), (242,240,233), (224,49,49), (245,159,0), (32,201,151)
def font(size, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_logo(size=1024):
    im = Image.new("RGB", (size, size), INK); d = ImageDraw.Draw(im); s = size/1024
    # Golden Gate towers + cables (original line work)
    for x in (300, 724):
        d.rectangle([x*s, 180*s, (x+34)*s, 662*s], fill=RED)
        d.rectangle([(x-26)*s, 330*s, (x+60)*s, 362*s], fill=RED)
        d.rectangle([(x-26)*s, 520*s, (x+60)*s, 552*s], fill=RED)
    for i in range(41):
        t = i/40; x = 80 + t*864
        y = 612 - 402*math.sin(math.pi*t)**1.4
        d.ellipse([(x-5)*s,(y-5)*s,(x+5)*s,(y+5)*s], fill=AMBER)
    d.rectangle([60*s, 654*s, 964*s, 674*s], fill=PAPER)
    # car silhouette
    car = [(180,760),(300,760),(380,690),(620,690),(720,760),(850,760),(880,800),(150,800)]
    d.polygon([(x*s,y*s) for x,y in car], fill=PAPER)
    d.polygon([(400*s,712*s),(500*s,712*s),(500*s,752*s),(368*s,752*s)], fill=INK)
    d.polygon([(524*s,712*s),(612*s,712*s),(676*s,752*s),(524*s,752*s)], fill=INK)
    for x in (300, 720):
        d.ellipse([(x-58)*s,742*s,(x+58)*s,858*s], fill=INK, outline=RED, width=int(14*s))
        d.ellipse([(x-18)*s,782*s,(x+18)*s,818*s], fill=AMBER)
    # speed lines
    for i, y in enumerate((716, 748, 780)):
        d.rectangle([(40+i*26)*s, y*s, (150+i*10)*s, (y+14)*s], fill=TEAL)
    d.text((512*s, 905*s), "SD2 PIT CREW", font=font(int(92*s)), fill=PAPER, anchor="mm")
    d.text((512*s, 972*s), "BEAT THE SNAIL", font=font(int(44*s)), fill=AMBER, anchor="mm")
    return im

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<rect width="1024" height="1024" fill="#0c0d10"/>
<g fill="#e03131"><rect x="300" y="180" width="34" height="520"/><rect x="724" y="180" width="34" height="520"/>
<rect x="274" y="330" width="86" height="32"/><rect x="274" y="520" width="86" height="32"/>
<rect x="698" y="330" width="86" height="32"/><rect x="698" y="520" width="86" height="32"/></g>
<path d="M80 640 Q512 60 944 640" fill="none" stroke="#f59f00" stroke-width="10" stroke-dasharray="4 26" stroke-linecap="round"/>
<rect x="60" y="692" width="904" height="20" fill="#f2f0e9"/>
<polygon points="180,760 300,760 380,690 620,690 720,760 850,760 880,800 150,800" fill="#f2f0e9"/>
<circle cx="300" cy="800" r="58" fill="#0c0d10" stroke="#e03131" stroke-width="14"/>
<circle cx="720" cy="800" r="58" fill="#0c0d10" stroke="#e03131" stroke-width="14"/>
<circle cx="300" cy="800" r="18" fill="#f59f00"/><circle cx="720" cy="800" r="18" fill="#f59f00"/>
<text x="512" y="935" font-family="monospace" font-size="92" font-weight="bold" fill="#f2f0e9" text-anchor="middle">SD2 PIT CREW</text>
<text x="512" y="990" font-family="monospace" font-size="44" fill="#f59f00" text-anchor="middle">BEAT THE SNAIL</text>
</svg>
"""

def make_video(results, out_mp4, poster):
    W, H, FPS, DUR = 1280, 720, 24, 12
    tracks = ["ingest", "index", "join", "traverse"]
    frames_dir = "/tmp/sd2-frames"; os.makedirs(frames_dir, exist_ok=True)
    logo = draw_logo(512)
    for f in range(FPS*DUR):
        t = f/FPS; im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
        # road + dashes moving
        d.rectangle([0, 560, W, H], fill=(24,26,32))
        off = int((t*420) % 160)
        for x in range(-160, W, 160):
            d.rectangle([x+off, 632, x+off+90, 646], fill=AMBER)
        # bridge silhouette
        for x in (240, 980):
            d.rectangle([x, 120, x+26, 560], fill=(120,28,28))
        pts = [(40 + i*30, 540 - 380*math.sin(math.pi*i/40)**1.4) for i in range(41)]
        d.line(pts, fill=(150,95,10), width=5)
        if t < 2.5:  # title card
            im.paste(logo.resize((420,420)), (70, 90))
            d.text((540, 210), "SPEED DEMON II", font=font(74), fill=PAPER)
            d.text((540, 300), "Pit Crew practice rig", font=font(42), fill=AMBER)
            d.text((540, 370), "4 tracks - slow languages - AI agents allowed", font=font(30), fill=TEAL)
            d.text((540, 430), "29 Jan - 1 Feb 2027 - $2,000 cash", font=font(30), fill=PAPER)
        elif t < 9.5:  # benchmark bars grow
            d.text((70, 60), "NAIVE (snail) vs FAST - real local runs", font=font(40), fill=PAPER)
            prog = min(1, (t-2.5)/1.6)
            for i, tr in enumerate(tracks):
                r = results[tr]; y = 150 + i*105
                d.text((70, y), tr.upper(), font=font(32), fill=PAPER)
                nw = 760; fw = max(14, 760 * r["fast"]["median_s"]/r["naive"]["median_s"])
                d.rectangle([300, y, 300+nw*prog, y+30], fill=(90,94,104))
                d.rectangle([300, y+38, 300+fw*prog, y+68], fill=TEAL)
                d.text((1080, y+12), f"{r['speedup']}x", font=font(38), fill=AMBER)
        else:  # score card
            tot = results["_total"]
            d.text((W//2, 190), "PRACTICE SCORE", font=font(44), fill=AMBER, anchor="mm")
            d.text((W//2, 320), f"{tot['score']} / 400", font=font(120), fill=PAPER, anchor="mm")
            d.text((W//2, 430), f"= {tot['mph']} mph on our practice formula", font=font(36), fill=TEAL, anchor="mm")
            d.text((W//2, 500), "Hash-gated. Same output, less time. Beat the snail.", font=font(30), fill=PAPER, anchor="mm")
        im.save(f"{frames_dir}/f{f:04d}.png")
        if f == FPS*5: im.save(poster)
    os.system(f"ffmpeg -y -loglevel error -framerate {FPS} -i {frames_dir}/f%04d.png "
              f"-c:v libx264 -pix_fmt yuv420p -movflags +faststart {out_mp4}")

if __name__ == "__main__":
    draw_logo(1024).save(os.path.join(ROOT, "assets/logo.png"))
    draw_logo(512).save(os.path.join(ROOT, "web/logo.png"))
    open(os.path.join(ROOT, "assets/logo.svg"), "w").write(SVG)
    results = json.load(open(os.path.join(ROOT, "results.json")))
    make_video(results, os.path.join(ROOT, "assets/demo.mp4"),
               os.path.join(ROOT, "assets/poster.png"))
    print("logo.png logo.svg demo.mp4 poster.png done")
