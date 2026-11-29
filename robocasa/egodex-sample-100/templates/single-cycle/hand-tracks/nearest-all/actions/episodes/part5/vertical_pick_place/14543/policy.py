import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · right hand moves toward keychain, picks it up, and holds it briefly before placing it down again
    unresolved('other', 'keychain', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · right hand carries keychain to container and places it inside
    unresolved('carry', 'keychain', 'container', 'The named object has no unique matching mask track.')


perform()
