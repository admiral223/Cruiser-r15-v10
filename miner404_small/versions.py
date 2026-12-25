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


_LA_NUDGE = ' This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit.'
_LA = list(ACTIVE_PLAN.steps)
for _i in (6, 8):
    assert _LA[_i].rewrites and _LA[_i].nudge, _i
    _LA[_i] = _replace(_LA[_i], rewrites=(("gpt-6.2-astra", "high"),), fallback=None, patch=True,
                       nudge=_LA_NUDGE + _LA[_i].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_LA))


_P14 = 14
assert len(ACTIVE_PLAN.steps) >= _P14
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=ACTIVE_PLAN.steps[:_P14])


_R25 = list(ACTIVE_PLAN.steps)
for _i in (1, 4):
    assert _R25[_i].rewrites[0][0] == 'gpt-6-astra', _i
    _R25[_i] = _replace(_R25[_i], rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_R25))


_SKC = list(ACTIVE_PLAN.steps)
assert _SKC[0].focus and _SKC[0].focus[0] == 'materials', _SKC[0].focus
_SKC[0] = _replace(_SKC[0], focus=('shapekc',))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_SKC))


_RL = (" Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
       " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo.")
_FS = list(ACTIVE_PLAN.steps)
assert "small visible details" in _FS[8].nudge and "raised decoration" not in _FS[8].nudge
_FS[8] = _replace(_FS[8], nudge=_FS[8].nudge + _RL)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_FS))



_VP = "\n\n" + "The current module is checked work, not a draft. Change a part only when you can name what is wrong with it against the photo. Copy every other part as it is, with its code, numbers, colours and textures unchanged: do not re-estimate, re-tune or re-write it on the way. A part the judge's notes say both versions capture, or name as better in the current module, counts as right unless the same notes or the photo show a fault in it. This limits nothing you fix: any part the photo or the notes show wrong, simplified or missing you may change, rebuild or add as boldly as the fix needs."
_VPS = list(ACTIVE_PLAN.steps)
assert _VPS[5].rewrites and not _VPS[5].patch and _VPS[5].rewrites[0][1] == 'max' and _VP not in _VPS[5].nudge
_VPS[5] = _replace(_VPS[5], nudge=_VPS[5].nudge + _VP)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_VPS))


_LE = list(ACTIVE_PLAN.steps)
assert len(_LE) == 14 and _LE[9].gate_views == 2 and not _LE[9].patch and _LE[5].rewrites[0][1] == 'max'
_PARTS = (" Before anything else, compare the reference photo with the current model part by part and find what a viewer would see"
          " as wrong at first glance. Fix these, the ones that cover the most of the picture first: a part the photo shows that the"
          " model lacks or only hints at with a stub or a plain block; a part whose colour or material plainly differs from the"
          " photo; a part with the wrong shape or size, or in the wrong place; a plain surface where the photo shows a pattern, a"
          " print or relief. Finish the two or three biggest of them completely, with real geometry where the photo shows depth,"
          " instead of many tiny touches. Do not add a part the photo does not show. Keep the pose, the overall proportions and"
          " every part that already matches as they are.")
ACTIVE_PLAN = _replace(ACTIVE_PLAN, full=tuple(_LE), steps=tuple(_LE[:5]) + (
    _replace(_LE[9], rewrites=(("gpt-6.3-astra", "high"),), fallback=None, patch=True, nudge=_PARTS),) * 9)


_LARGE = ACTIVE_PLAN  # the plan for large photos starts from here, see the end
FULL_ROUNDS = 4  # rounds with whole modules before the edits by gpt-6.3-astra
QUARTERS = ""  # which of these edits also get the photo in four overlapping parts: "all", "first" or "" (none)
_KEEP = " Keep the pose, the overall proportions and every part that already matches as they are."
assert _PARTS.endswith(_KEEP) and QUARTERS in ("all", "first", "")
_SIGHT = (" The photo is often taken from higher up than the two level views: a rim, an opening or a top face that only looks flatter"
          " there is no fault. Judge it in the view from above.")
_FIRST = (_PARTS.removesuffix(_KEEP) + " Correct the outline and the proportions of the whole object as well where they are off,"
          " before any detail." + _SIGHT + " Where a part is wrong as a whole, replace all of its lines with a new part instead of tuning"
          " its numbers. Keep the pose and every part that already matches as they are. Send all of this as edits, the proportions"
          " too: do not return the complete module." + _PLAYBOOK)
_LATER = _PARTS.removesuffix(_KEEP) + _SIGHT + _KEEP
_EDIT = _replace(ACTIVE_PLAN.steps[-1], nudge=_LATER, quarters=QUARTERS == "all", gate_views=4)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=ACTIVE_PLAN.steps[:FULL_ROUNDS] + (_replace(_EDIT, nudge=_FIRST, quarters=QUARTERS != ""),)
                       + (_EDIT,) * (len(_LE) - FULL_ROUNDS - 1), late_first=FULL_ROUNDS)
MORE_FROM = 32000  # a module this long after FULL_ROUNDS rounds gets one more of them before the edits; 0: never
ACTIVE_PLAN = _replace(ACTIVE_PLAN, more_from=MORE_FROM)
FOUR_FROM = 3  # from this round on a whole-module round is checked from four views as well; 0: never
if FOUR_FROM:
    _FOUR = lambda steps: tuple(_replace(step, gate_views=4) if k >= FOUR_FROM - 1 and step.gate_views == 2 else step for k, step in enumerate(steps))
    ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=_FOUR(ACTIVE_PLAN.steps), full=_FOUR(ACTIVE_PLAN.full))


LARGE_FROM = 1200  # pixels of the photo's longer side from which on the draft comes from gpt-6.3-astra and edits by it follow at once; 0: every photo
DRAFT_EFFORT = "xhigh"  # thinking of that draft
DRAFT_CAP = 32000  # its output cap, thinking included
SURFACES = (" Work from the largest surfaces down: put right a body, a wall, a roof or any other big area that still differs from"
            " the photo before you touch a small part.")  # closes both edit texts of large photos; "" leaves it out
FORM_LARGE = False  # from the second edit by gpt-6.3-astra on, large photos only: crude forms, even patterns and wrong materials first
_FORM = (" Nearly every part the photo shows is in the model by now; what still gives the model away is how its parts are made. Before anything else,"
         " compare the reference photo with the current model part by part and find what a viewer would see as made too simply or drawn by a computer."
         " Fix these, the ones that cover the most of the picture first: a part that is only a thin strip, a slab, a bead, a stub or a smooth lump where"
         " the photo shows a true form: rebuild it with real geometry, with the thickness, facets, rounding, joints and depth of the photo; a pattern"
         " that is too even, such as equal dots, straight dashes, parallel scratches, neat rings or identical copies: draw it as the photo has it,"
         " uneven, in its own scale and number, gathered where the photo has it gathered; a surface of the wrong material: clear where the photo is"
         " clear, polished, velvety, wet or dull where the photo shows that, deep colours without a pale or grey veil. If a part the photo shows is"
         " still missing, add it. Finish each of them completely before the next one. Do not add a part the photo does not show." + _KEEP)
SHORT_LATE = True  # from the second edit by gpt-6.3-astra on, large and small photos: high effort already when pipeline.SHORT_NEED output tokens fit, the most important changes first
_START = (_PARTS.removesuffix(_KEEP) + " The current module is a first draft: correct the outline and the proportions of the whole"
          " object as well, before any detail. Where a part is wrong as a whole, replace all of its lines with a new part instead"
          " of tuning its numbers. Keep every part that already matches as it is. Send all of this as edits, the proportions too:"
          " do not return the complete module." + SURFACES + _PLAYBOOK)
_EDIT = _replace(_LARGE.steps[-1], nudge=(_FORM if FORM_LARGE else _LARGE.steps[-1].nudge) + SURFACES)
ACTIVE_PLAN = _replace(_LARGE, drafts=(Draft(start='plain', model='gpt-6.3-astra', effort=DRAFT_EFFORT, cap=DRAFT_CAP),),
                       steps=(_replace(_EDIT, nudge=_START),) + (_EDIT,) * 13, late_first=0, usual=_replace(ACTIVE_PLAN, short_late=SHORT_LATE), usual_below=LARGE_FROM,
                       short_late=SHORT_LATE, vertex_once=240000)


SOL_START = True  # every photo begins with the draft of the plan for small photos, then SOL_ROUNDS whole rounds, then LARGE_EDITS edits by gpt-6.3-astra with the texts for its size; False: the plans above
SOL_ROUNDS = 1  # 0 or 1
LARGE_EDITS = 3
SOL_SIZES = "all"  # "all", "large" or "small": the photos that begin this way; the others keep their plan
FIRST_LONG = ("xhigh", 29000)  # thinking and output cap of the first large edit of these photos where the money holds the whole cap; () = as the later ones


def sol_start(plan, rounds, edits, sizes):
    small = plan.usual
    short = lambda one, late: _replace(one, drafts=small.drafts, steps=(small.steps[:rounds] + late)[:len(small.steps)], late_first=rounds, more_from=0,
                                       late_most=edits, short_late=SHORT_LATE, first_long=FIRST_LONG)
    assert sizes in ("all", "large", "small")
    return _replace(plan if sizes == "small" else short(plan, plan.steps), usual=small if sizes == "large" else short(small, small.steps[FULL_ROUNDS:]))


if SOL_START:
    ACTIVE_PLAN = sol_start(ACTIVE_PLAN, SOL_ROUNDS, LARGE_EDITS, SOL_SIZES)
