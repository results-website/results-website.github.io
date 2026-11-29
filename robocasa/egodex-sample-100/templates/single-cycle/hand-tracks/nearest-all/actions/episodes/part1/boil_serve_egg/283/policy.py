import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_pot_1_1(selected_object):
    # Right hand, source frames 66–66.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 66
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def perform():
    object_pot_1 = 'proposed-1'
    object_knob_2 = 'phase-knob'
    object_drawer_3 = 'phase-drawer'
    object_egg_4 = 'nearest'
    object_bowl_5 = 'proposed-2'
    object_ladle_6 = 'proposed-3'

    # Phase 1 · picks up pot from hanging rack
    held_position, held_wrist = carry_pot_1_1(object_pot_1)
    raise RuntimeError('Phase 1: The approach supports a gripper closure. The proposed carry has no measured displacement here.')

    # Phase 2 · fills pot with water from faucet
    unresolved('use_tool', 'pot', 'sink', 'The tool’s effect on its target is unmeasured.')

    # Phase 3 · places pot on stove burner
    unresolved('carry', 'pot', 'stove', 'No preceding acquisition establishes this hold.')

    # Phase 4 · turns stove knob to heat pot
    unresolved('operate_fixture', 'knob', 'stove', 'The device needs a tracked joint and a measured change of state.')

    # Phase 5 · opens oven drawer
    unresolved('operate_fixture', 'drawer', 'oven', 'The device needs a tracked joint and a measured change of state.')

    # Phase 6 · retrieves egg from drawer
    unresolved('carry', 'egg', 'pot', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 7 · turns stove knob to adjust heat
    unresolved('operate_fixture', 'knob', 'stove', 'The device needs a tracked joint and a measured change of state.')

    # Phase 8 · picks up bowl from counter
    unresolved('carry', 'bowl', 'counter', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 9 · scoops liquid from pot into bowl
    unresolved('use_tool', 'ladle', 'pot', 'The tool’s effect on its target is unmeasured.')

    # Phase 10 · carries bowl away from stove
    unresolved('carry', 'bowl', 'counter', 'No preceding acquisition establishes this hold.')


perform()
