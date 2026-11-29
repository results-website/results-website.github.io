import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_dice_1 = 'nearest'

    # Phase 1 · hand rolls dice on fabric surface
    unresolved('roll', 'dice', 'none', 'The rolling object needs a continuous measured surface path.')


perform()
