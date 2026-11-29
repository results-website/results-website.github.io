import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand picks up a marble from the tray.
    unresolved('carry', 'marble', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand carries the marble to another position on the tray.
    unresolved('carry', 'marble', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand places the marble down on the tray.
    unresolved('carry', 'marble', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · Hand picks up another marble and moves it around the tray.
    unresolved('carry', 'marble', 'none', 'The named object has no unique matching mask track.')


perform()
