import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_power_strip_1 = 'proposed-1'
    object_white_cable_2 = 'proposed-2'

    # Phase 1 · hands move toward power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · plug black cord into power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · adjust position of power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · plug white cable into power strip
    unresolved('other', 'white cable', 'power strip', 'The proposed effect has no grounded execution primitive.')


perform()
