import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · The right hand holds a red-handled screwdriver and applies downward pressure to turn a screw into a green block held steady by the left hand.
    unresolved('use_tool', 'screwdriver', 'none', 'The named object has no unique matching mask track.')


perform()
