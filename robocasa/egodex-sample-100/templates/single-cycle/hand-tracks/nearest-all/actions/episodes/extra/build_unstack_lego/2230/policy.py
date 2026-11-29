import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · left hand picks up the stack
    unresolved('carry', 'stack', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · both hands hold and rotate the stack
    unresolved('other', 'stack', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · both hands disassemble the stack
    unresolved('other', 'stack', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · right hand carries the block away
    unresolved('carry', 'block', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · left hand carries the block away
    unresolved('carry', 'block', 'none', 'The named object has no unique matching mask track.')


perform()
