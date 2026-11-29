import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_power_strip_1 = 'proposed-1'
    object_white_plug_2 = 'nearest'

    # Phase 1 · person moves hands toward power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · person holds power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · person plugs white plug into power strip
    unresolved('other', 'white plug', 'power strip', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · person adjusts white plug on power strip
    unresolved('other', 'white plug', 'power strip', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · person lets go of power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
