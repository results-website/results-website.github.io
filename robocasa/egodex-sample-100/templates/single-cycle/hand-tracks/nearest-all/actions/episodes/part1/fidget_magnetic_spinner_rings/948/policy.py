import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · right hand picks up the keychain from the table.
    unresolved('carry', 'keychain', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · right hand holds the keychain still above the table.
    unresolved('other', 'keychain', 'none', 'The named object has no unique matching mask track.')


perform()
