import numpy as np


def transfer(robot, grasp_offset_m, camera="agentview"):
    """Supply the grasp TCP offset from the object's center in robot-base metres."""
    item = 'orange triangle block'
    source = 'dark blue bowl'
    destination = 'container lid'
    lift_m = 0.0748  # wrist rise from estimated lift-off to peak
    q = [0.1529169, 0.7817881, 0.1241784, -0.591611]  # fitted SO-101 grasp orientation, wxyz

    _, start = measure(robot, f"{item} at the {source}", destination, camera)
    grasp = np.array(start["object"]["center_m"]) + grasp_offset_m
    def move(xyz):
        go(robot, xyz, q)

    value(robot.move_to(gripper="open"))
    move(grasp + up(lift_m))
    move(grasp)
    value(robot.move_to(gripper="close"))
    move(grasp + up(lift_m))

    tcp, held = measure(robot, item, destination, camera)
    object_rise = held["object"]["center_m"][2] - start["object"]["center_m"][2]
    if object_rise < 0.5 * lift_m:
        raise Replan("The measured object did not rise enough. Inspect the grasp.")

    # Raise the object's bottom above the destination rim before crossing.
    gap_m = 0.01  # chosen clearance and release margin
    extra_lift = max(0, held["destination"]["top_z_m"] + gap_m - held["object"]["bottom_z_m"])
    if extra_lift > 0:
        move(tcp + up(extra_lift))
    over_destination = tcp + up(extra_lift)
    over_destination[:2] -= held["object_to_destination_xy_offset_m"]
    move(over_destination)

    tcp, over = measure(robot, item, destination, camera)
    if not over["object_center_inside_destination_footprint"]:
        raise Replan("The object is off target. Re-localize before lowering.")
    if over["destination"]["support_surface_kind"] != "floor":
        raise Replan("The supporting surface is unresolved. Inspect another view.")
    descent = over["object_bottom_minus_destination_support_m"] - gap_m
    if descent < 0:
        raise Replan("The object is already below the intended release height.")
    release = tcp - up(descent)
    move(release)
    value(robot.move_to(gripper="open"))
    move(release + up(lift_m))

    _, final = measure(robot, item, destination, camera)
    if not (final["object_center_inside_destination_footprint"]
            and final["resting_height_consistent"]
            and final["object_inside_destination_volume"]):
        raise Replan("Fresh geometry does not establish the requested placement.")
    return value(robot.finish(note=f"Measured {item} in {destination} at resting height."))


class Replan(RuntimeError):
    """Inspect the current observation and revise the proposed action."""


def value(receipt):
    if not receipt["success"]:
        raise Replan(receipt)
    return receipt["value"]


def up(metres):
    return np.array([0.0, 0.0, metres])


def measure(robot, item, destination, camera):
    observation = value(robot.observe())
    handle = observation["observation_handle"]
    item_id = value(robot.point(prompt=item, observation_handle=handle, camera_name=camera))["detection_id"]
    dest_id = value(robot.point(prompt=destination, observation_handle=handle, camera_name=camera))["detection_id"]
    pair = value(robot.measure_object_geometry(item_id, dest_id))
    if any(pair[k]["quality"] != "measured" for k in ("object", "destination")):
        raise Replan("Geometry has low confidence. Check object identities and the camera view.")
    tcp = np.array(observation["robot_state"]["end_effector_position_m"], dtype=float)
    return tcp, pair


def go(robot, xyz, q):
    args = dict(position=xyz.tolist(), quaternion=q, max_duration_s=30)
    timing = value(robot.preview_motion("move_to", args))
    if not timing["command_time_feasible"]:
        raise Replan("The requested move exceeds its duration budget.")
    motion = value(robot.move_to(**args))
    if motion.get("endpoint_reached") is not True:
        raise Replan(motion)
