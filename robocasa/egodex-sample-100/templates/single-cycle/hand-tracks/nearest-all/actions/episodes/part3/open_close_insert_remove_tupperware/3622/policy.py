import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_container_1 = 'proposed-1'
    object_rubber_duck_2 = 'nearest'

    # Phase 1 · picks up container and rotates it slightly
    unresolved('carry', 'container', 'none', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 2 · opens the container lid
    unresolved('operate_fixture', 'container', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 3 · removes yellow rubber duck from container
    unresolved('other', 'rubber duck', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · moves yellow rubber duck on table
    unresolved('other', 'rubber duck', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · removes pink rubber duck from container
    unresolved('other', 'rubber duck', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 6 · moves pink rubber duck on table
    unresolved('other', 'rubber duck', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
