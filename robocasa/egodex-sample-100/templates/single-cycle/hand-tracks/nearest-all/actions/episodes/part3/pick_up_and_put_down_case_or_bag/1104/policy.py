import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up briefcase from corner
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · puts briefcase down on table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · picks up briefcase from table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · puts briefcase down on table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · picks up briefcase from table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · puts briefcase down on table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 7 · picks up briefcase from table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 8 · puts briefcase down on table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')

    # Phase 9 · picks up briefcase from table
    unresolved('carry', 'briefcase', 'none', 'The named object has no unique matching mask track.')


perform()
