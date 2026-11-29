import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_bowl_1 = 'proposed-1'

    # Phase 1 · hands hover over tray
    unresolved('other', 'tray', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · right hand reaches for bowl
    unresolved('other', 'bowl', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · right hand picks up marker from tray
    unresolved('other', 'marker', 'tray', 'The named object has no unique matching mask track.')

    # Phase 4 · right hand moves marker to bowl
    unresolved('other', 'marker', 'bowl', 'The named object has no unique matching mask track.')

    # Phase 5 · right hand drops marker into bowl
    unresolved('other', 'marker', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · hands rest on table
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
