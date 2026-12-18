from .pipeline import Draft, StagePlan, Step

ACTIVE_PLAN = StagePlan(
    drafts=(

        Draft(start='plain', model='gpt-6.2-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'max'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),

        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)



from dataclasses import replace as _replace
from .prompts import PLAYBOOK as _PLAYBOOK
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_replace(step, nudge=step.nudge + _PLAYBOOK) if index in (2, 4) else step
                                               for index, step in enumerate(ACTIVE_PLAN.steps)))





ACTIVE_PLAN = _replace(ACTIVE_PLAN, tail=(ACTIVE_PLAN.steps[-1],) * 2)



_SM_ST = (" Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
          " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo, and give every"
          " board, plate, band, ring, strap and cushion the thickness the photo shows relative to its width.")
_SM_CK = (" Also check that raised decorations stand out as real geometry and that boards, plates, bands and cushions have the"
          " photo's thickness.")
_SM_GL = (" Also make glass, clear plastic, mesh and other see-through parts look as they do in the photo: visible edges and rims,"
          " the right tint and reflections, and enough opacity that they do not fade into the background.")
_SM_TX = (" Also reproduce every piece of text, number, scale mark and engraving the photo shows, legibly, at the photo's size"
          " and place.")
_SM = list(ACTIVE_PLAN.steps)
for _i in (1, 4, 6):
    assert _SM[_i].rewrites == (("gpt-6-astra", "high"),), _SM[_i].rewrites
    _SM[_i] = _replace(_SM[_i], rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"))
for _i, _t in ((0, _SM_ST), (1, _SM_CK), (3, _SM_GL), (4, _SM_TX)):
    _SM[_i] = _replace(_SM[_i], nudge=_SM[_i].nudge + _t)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_SM), tail=(_SM[-1],) * 2)


_P14 = 14
assert len(ACTIVE_PLAN.steps) >= _P14
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=ACTIVE_PLAN.steps[:_P14])



_FX = list(ACTIVE_PLAN.steps)
_UNITS = [globals()[_k] for _k in ("_SM_ST", "_SM_CK", "_INV", "_SF_PARTS", "_GROW") if _k in globals()]
_STAY = [globals()[_k] for _k in ("_KEEP",) if _k in globals()]
_moved = []
for _i in (0, 1):
    _n = _FX[_i].nudge or ""
    for _u in _UNITS:
        while _u in _n:
            _n = _n.replace(_u, "", 1); _moved.append(_u)
    _rest = _n
    for _u in _STAY:
        _rest = _rest.replace(_u, "")
    assert not _rest.strip(), ("fx: unknown text left in round", _i + 1, _rest[:80])
    _FX[_i] = _replace(_FX[_i], nudge=_n)
for _u in _moved:
    for _j in range(2, len(_FX)):
        if _FX[_j].patch or not _FX[_j].rewrites or _u in (_FX[_j].nudge or ""):
            continue
        _FX[_j] = _replace(_FX[_j], nudge=(_FX[_j].nudge or "") + _u)
        break
for _j, _s in enumerate(_FX):
    if _s.nudge and "\n- " in _s.nudge:
        _FX[_j] = _replace(_s, nudge=_s.nudge.replace(" of the object's size. Also", " of the object's size.\nAlso"))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_FX), tail=(_FX[-1],) * 2)



_OF = ' First compare the reference photo and current render for the outer silhouette, overall width-to-height ratio, and the relative size and connection of the main masses. If one of these is visibly wrong, correct the largest such error before changing tassels, text, relief, color, or other small decorations. Preserve parts whose shape already matches the photo.'
_OFS = list(ACTIVE_PLAN.steps)
assert 'shape' in ''.join(_OFS[0].focus) and not _OFS[0].patch and _OF not in _OFS[0].nudge
_OFS[0] = _replace(_OFS[0], nudge=_OF + _OFS[0].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_OFS))



_S1M3 = list(ACTIVE_PLAN.steps)
assert _S1M3[0].focus == _S1M3[1].focus == ("materials", "shape") and _S1M3[0].nudge == _OF and not _S1M3[1].nudge
assert _S1M3[2].focus == () and _PLAYBOOK in _S1M3[2].nudge and not any(s.patch for s in _S1M3[:3])
assert _S1M3[0].rewrites == _S1M3[1].rewrites == _S1M3[2].rewrites
_S1M3[0] = _replace(_S1M3[0], focus=("shapekc",))
_S1M3[1], _S1M3[2] = _S1M3[2], _replace(_S1M3[1], focus=("materials",))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_S1M3))




_M34 = list(ACTIVE_PLAN.steps)
assert len(_M34) == 14 and _M34[2].focus == ("materials",) and _SM_GL in _M34[3].nudge and _SM_TX.strip() in _M34[4].nudge
assert _M34[6].rewrites == (("gpt-6.2-sol", "xhigh"),) and not _M34[6].patch and not _M34[6].focus
_M34 = _M34[:3] + [_M34[2]] + _M34[3:6] + _M34[7:]
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_M34))
