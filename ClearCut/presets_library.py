import json
from presets import fire as f, indoor as i, border as b
PRESETS = {
 "Realistic Fire Flicker": f.flicker, "Warm Forge Pulse": f.forge, "Ember Chase": f.embers,
 "Soft Breathing Warm White": i.breathe, "Aurora Gradient": i.aurora, "Velvet Gold Sweep": i.velvet,
 "Slow Neon Wave": i.neon, "Candlelight Glow": i.candle,
 "Comet Chase": b.chase, "Wipe Reveal": b.wipe, "Police/Strobe Accent": b.strobe,
 "Rainbow Runner": b.rainbow, "Meteor Trail": b.meteor, "Dual Wave": b.dual_wave}

def clip(preset="Comet Chase", start=0.0, duration=0.0, **kw):
    return dict(preset=preset, start=start, duration=duration, speed=1.0,
                brightness=1.0, gamma=2.2, offset=0.0, media="") | kw

# combos: [Port 1 track, Port 2 track]
COMBOS = {
 "Fire Inner + Gold Border Chase": [[clip("Comet Chase")], [clip("Realistic Fire Flicker")]],
 "Wipe Reveal to Dual Wave": [[clip("Wipe Reveal", 0, 4), clip("Dual Wave", 4)],
                              [clip("Wipe Reveal", 3, 4), clip("Dual Wave", 7)]],
 "Indoor Luxury Pulse": [[clip("Velvet Gold Sweep")], [clip("Soft Breathing Warm White")]]}

def save_preset(path, c): json.dump(c, open(path, "w"), indent=2)
def load_preset(path): return clip() | json.load(open(path))
