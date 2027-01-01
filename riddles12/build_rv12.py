src = open('/home/claude/riddles4/rv4.py').read().split('\n')
head = '\n'.join(src[:449]); tail = '\n'.join(src[945:])
head = head.replace("sys.path.insert(0, '/home/claude/riddles4')", "sys.path.insert(0, '/home/claude/riddles4'); sys.path.insert(0, '/home/claude/riddles10'); sys.path.insert(0, '/home/claude/riddles11'); sys.path.insert(0, '/home/claude/riddles12')\nimport mlpatch   # Malayalam on-screen text (Manjari via mltext)")
head = head.replace('from script4 import B, SPK, SECTIONS', 'from script12 import B, SPK, SECTIONS')
head = head.replace("OUT = '/home/claude/riddles4/out'", "OUT = '/home/claude/riddles12/out'")
head = head.replace("NAME = 'KP_Hard_Malayalam_Riddles_4_YouTube'", "NAME = 'KP_Hard_Malayalam_Riddles_12_YouTube'")
head = head.replace('"""Hard Malayalam Riddles #4 renderer', '"""Hard Malayalam Riddles #12 renderer (rv4 generic head + mid10 + rv4 tail; Malayalam on-screen text)')
R = [("BADGE = {'r1': 'RIDDLE 1/6', 'r2': 'RIDDLE 2/6', 'r3': 'RIDDLE 3/6', 'r4': 'RIDDLE 4/6', 'r5': 'RIDDLE 5/6', 'r6': 'RIDDLE 6/6'}",
      "BADGE = {f'r{k}': f'കടങ്കഥ {k}/6' for k in range(1, 7)}"),
     ("ww = text_w(ctx, 'RIDDLE ' + sec[1], 76) + 90", "ww = text_w(ctx, 'കടങ്കഥ ' + sec[1], 76) + 90"),
     ("text(ctx, 'RIDDLE ' + sec[1], 0, 26, 76, '#ffd23f', alpha=p)", "text(ctx, 'കടങ്കഥ ' + sec[1], 0, 26, 76, '#ffd23f', alpha=p)"),
     ("rrect(ctx, -360, -48, 720, 96, 48); ctx.set_source_rgba(0.9, 0.12, 0.1, 0.92); ctx.fill()", "rrect(ctx, -470, -48, 940, 96, 48); ctx.set_source_rgba(0.9, 0.12, 0.1, 0.92); ctx.fill()"),
     ("for dx in (-300, -278):", "for dx in (-410, -388):"),
     ("text(ctx, 'PAUSE THE VIDEO AND THINK', 22, 15, 38, '#ffffff')", "text(ctx, 'വീഡിയോ പോസ് ചെയ്ത് ആലോചിക്കൂ', 22, 15, 40, '#ffffff')"),
]
for a, b in R:
    assert a in tail, a; tail = tail.replace(a, b)
assert 'RIDDLE' not in tail.replace('Riddles', ''), [l for l in tail.split('\n') if 'RIDDLE' in l]
mid = ''.join(open(f).read() + '\n' for f in ['/home/claude/riddles10/mid10_top.py', '/home/claude/riddles10/mid10_wr.py', '/home/claude/riddles10/mid10_mid.py', '/home/claude/riddles11/auto9.py', '/home/claude/riddles11/mid11_mid.py', '/home/claude/riddles12/mid12_mid.py'])
open('/home/claude/riddles12/rv12.py', 'w').write(head + '\n' + mid + '\n' + tail)
print('ok')
