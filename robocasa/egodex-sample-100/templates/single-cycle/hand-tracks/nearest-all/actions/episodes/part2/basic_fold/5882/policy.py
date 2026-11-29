import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up crumpled cloth from bed
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · unfolds cloth on bed
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · spreads cloth flat on bed
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · aligns edges of cloth on bed
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · folds cloth in half lengthwise
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · folds cloth again to make smaller rectangle
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')


perform()
