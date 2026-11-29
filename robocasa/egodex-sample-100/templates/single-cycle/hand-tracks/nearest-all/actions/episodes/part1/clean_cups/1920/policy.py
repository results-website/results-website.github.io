import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · person carries cup around while pressing blue ball inside
    unresolved('carry', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · person carries cup around while turning it over to show blue ball inside
    unresolved('carry', 'cup', 'none', 'The named object has no unique matching mask track.')


perform()
