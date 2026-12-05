"""Calm voice builder for Tiny Meadow Tales.
Splits every line at punctuation, voices each phrase separately and puts REAL pauses
between phrases, so commas, full stops, questions and '...' are heard clearly."""
import re, subprocess, tempfile, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
SR = 24000
PAUSE = {',': 0.32, ';': 0.42, ':': 0.42, '—': 0.42, '.': 0.68, '!': 0.68, '?': 0.72, '…': 0.95}
_k = None
def _kok():
    global _k
    if _k is None: _k = Kokoro(os.path.join(os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro')), 'kokoro-v1.0.onnx'), os.path.join(os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro')), 'voices-v1.0.bin'))
    return _k

def phrases(text):
    text = text.replace('...', '…').replace(' - ', ' — ')
    parts = re.findall(r'[^,;:—.!?…]+[,;:—.!?…]*', text)
    out = []
    for p in parts:
        p = p.strip()
        if not p: continue
        m = re.search(r'[,;:—.!?…]+$', p)
        punct = m.group(0) if m else '.'
        key = '…' if '…' in punct else ('?' if '?' in punct else ('!' if '!' in punct else punct[-1]))
        out.append((p, PAUSE.get(key, 0.5)))
    return out

def trim(a, thr_db=-45, pad=0.04):
    h = int(SR*0.01); n = len(a)//h
    if n == 0: return a
    e = 20*np.log10(np.sqrt((a[:n*h].reshape(n, h)**2).mean(1))+1e-9)
    idx = np.where(e > thr_db)[0]
    if len(idx) == 0: return a
    s = max(0, idx[0]*h - int(pad*SR)); t = min(len(a), (idx[-1]+1)*h + int(pad*SR))
    a = a[s:t].copy()
    f = int(0.025*SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    return a

def say(text, voice, speed, pitch=1.0, lang=None):
    """Returns float32 mono audio at 24 kHz with natural punctuation pauses
    (no trailing pause; the caller adds the between-line gap)."""
    lang = lang or ('en-gb' if voice.startswith('b') else 'en-us')
    chunks = []
    ph = phrases(text)
    for i, (p, gap) in enumerate(ph):
        a, _ = _kok().create(p, voice=voice, speed=speed, lang=lang)
        chunks.append(trim(np.asarray(a, np.float32)))
        if i < len(ph)-1: chunks.append(np.zeros(int(gap*SR), np.float32))
    a = np.concatenate(chunks)
    if abs(pitch-1.0) > 1e-3:
        with tempfile.TemporaryDirectory() as d:
            i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav')
            sf.write(i, a, SR)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', i, '-af',
                f'asetrate={int(SR*pitch)},aresample={SR},atempo={1/pitch:.5f}', o], check=True)
            a, _ = sf.read(o, dtype='float32')
    return a

def soften(a):
    """Gentle warmth only: no echo (echo smears words together)."""
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav')
        sf.write(i, a, SR)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', i, '-af',
            'highpass=f=80,lowpass=f=9000,acompressor=threshold=-22dB:ratio=2:attack=15:release=200,loudnorm=I=-19:TP=-2',
            '-ar', str(SR), o], check=True)
        b, _ = sf.read(o, dtype='float32')
    return b

def build_track(lines):
    """lines: list of dicts {text, voice, speed, pitch, gap_after}.
    Places every line strictly AFTER the previous one ends (never overlapping) and
    returns (audio, [(start, end) per line]) so subtitles and lip-sync use real times."""
    out, times, t = [], [], 0.0
    for L in lines:
        a = soften(say(L['text'], L['voice'], L['speed'], L.get('pitch', 1.0)))
        times.append((t, t+len(a)/SR)); out.append(a); t += len(a)/SR
        g = np.zeros(int(L.get('gap_after', 0.7)*SR), np.float32); out.append(g); t += len(g)/SR
    for (s1, e1), (s2, e2) in zip(times, times[1:]):
        assert s2 >= e1 + 0.3, 'lines overlap or too close'
    return np.concatenate(out), times
