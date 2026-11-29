import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_toy_burger_1 = 'nearest'

    # Phase 1 · adjust position of foil packet on bed
    unresolved('other', 'foil packet', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · open top of foil packet
    unresolved('other', 'foil packet', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · remove contents from foil packet
    unresolved('other', 'foil packet', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · lift toy burger from foil and place on blue plate
    unresolved('carry', 'toy burger', 'blue plate', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 5 · hold toy burger above blue plate
    unresolved('other', 'toy burger', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
