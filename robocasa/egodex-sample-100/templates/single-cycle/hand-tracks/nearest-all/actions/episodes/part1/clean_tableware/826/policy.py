import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_sponge_1 = 'nearest'

    # Phase 1 · holds sponge with right hand, moves it slightly to adjust grip
    unresolved('carry', 'sponge', 'none', 'The near hand did not translate 2 cm.')

    # Phase 2 · rotates sponge slightly while holding it
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · continues rotating sponge slowly
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · keeps rotating sponge gently
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · maintains slow rotation of sponge
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 6 · continues gentle rotation of sponge
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 7 · keeps rotating sponge at steady pace
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 8 · continues slow rotation of sponge
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 9 · maintains consistent rotation of sponge
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 10 · finishes rotating sponge, holds steady position
    unresolved('other', 'sponge', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
