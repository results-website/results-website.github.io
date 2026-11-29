import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up the yellow cup
    unresolved('carry', 'yellow cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · pours water from the yellow cup into the gray tray
    unresolved('use_tool', 'yellow cup', 'gray tray', 'The named object has no unique matching mask track.')


perform()
