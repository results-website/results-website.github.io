import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_power_strip_1 = 'nearest'

    # Phase 1 · adjusts position of power strip on bed
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · unplugs white plug from power strip
    unresolved('other', 'power strip', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · holds white plug after unplugging from power strip
    unresolved('other', 'white plug', 'none', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')


perform()
