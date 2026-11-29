import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_cloth_1 = 'nearest'

    # Phase 1 · person holds yellow cloth with both hands, slightly adjusting grip
    unresolved('other', 'cloth', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · person begins to twist cloth between hands
    unresolved('other', 'cloth', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · person continues twisting cloth, applying pressure
    unresolved('other', 'cloth', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · person releases twist, adjusts grip on cloth again
    unresolved('other', 'cloth', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
