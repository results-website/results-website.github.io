import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up red book and turns it to show spine
    unresolved('carry', 'book', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · places red book upright next to box
    unresolved('carry', 'book', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · picks up blue book and places it next to red book
    unresolved('carry', 'book', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · picks up green book and places it next to blue book
    unresolved('carry', 'book', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · picks up green book and places it next to blue book
    unresolved('carry', 'book', 'none', 'The named object has no unique matching mask track.')


perform()
