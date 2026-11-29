import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up paintbrush from cup
    unresolved('carry', 'paintbrush', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · dips brush into yellow paint
    unresolved('use_tool', 'paintbrush', 'watercolor palette', 'The named object has no unique matching mask track.')

    # Phase 3 · paints on paper
    unresolved('strokes', 'paintbrush', 'paper', 'The named object has no unique matching mask track.')


perform()
