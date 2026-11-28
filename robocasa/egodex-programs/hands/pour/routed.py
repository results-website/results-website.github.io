import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    brace, brace_q = sample_grasp_pose('gray cup')
    open_gripper_arm0()
    goto_pose_arm0(brace, brace_q, z_approach=0.05)
    close_gripper_arm0()
    receiver, _, extent = get_object_pose("rim of " + 'gray cup', return_bbox_extent=True)
    src, _, _ = get_object_pose("rim of " + 'cola bottle', return_bbox_extent=True)
    toward = src - receiver
    toward[2] = 0.
    axis = np.cross([0., 0., 1.], toward / max(np.linalg.norm(toward), 1e-6))
    tilt = Rotation.from_rotvec(axis * np.deg2rad(8.6))
    initial = Rotation.from_quat(np.roll(brace_q, -1))
    height = max(0.0, 0.5 * max(extent[:2]) * np.linalg.norm(tilt.as_rotvec()) + 0.012)
    raised = brace + [0., 0., height]
    goto_pose_arm0(raised, brace_q)
    goto_pose_arm0(raised, np.roll((tilt * initial).as_quat(), 1))

    tool = 'cola bottle'
    target = 'gray cup'
    # Demonstration frames 0–17
    grasp, q = sample_grasp_pose(tool)
    open_gripper_arm1()
    goto_pose_arm1(grasp, q, z_approach=0.06)
    close_gripper_arm1()
    # Demonstration frames 17–17
    mouth, _, _ = get_object_pose("rim of " + tool, return_bbox_extent=True)
    receiver, _, size = get_object_pose("rim of " + target, return_bbox_extent=True)
    pour = PourMotion(grasp, q, mouth, receiver, size)
    pour.lift_and_position()
    # Demonstration frames 17–143
    pour.tilt_to(degrees=61.8)
    # Demonstration frames 143–159
    pour.tilt_to(degrees=9.5)


    # Release after the working hand finishes.
    goto_pose_arm0(raised, brace_q)
    goto_pose_arm0(brace, brace_q)
    open_gripper_arm0()


class PourMotion:
    def __init__(self, grasp, quat, mouth, receiver, receiver_size):
        self.grasp=np.asarray(grasp)
        self.rest=Rotation.from_quat(np.roll(quat,-1))
        direction=np.asarray(receiver) - mouth
        direction[2]=0.
        direction/=np.linalg.norm(direction)
        self.axis=np.cross([0.,0.,1.],direction)
        self.offset=np.asarray(mouth)-grasp
        # Target the receiving opening, leaving room for the edge of the pouring vessel.
        self.pivot=np.asarray(receiver)+[0.,0.,max(.04,.42*min(receiver_size[:2]))]
        self.angle=0.
        self.q=quat

    def lift_and_position(self):
        p=self.pivot-self.offset
        goto_pose_arm1(self.grasp+[0.,0.,max(.09,p[2]-self.grasp[2])],self.q)
        goto_pose_arm1(p,self.q)

    def tilt_to(self,degrees):
        # Rotate about the vessel mouth so it stays over the receiver.
        steps=max(1,int(np.ceil(abs(degrees-self.angle)/14)))
        for angle in np.linspace(self.angle,degrees,steps+1)[1:]:
            turn=Rotation.from_rotvec(self.axis*np.deg2rad(angle))
            goto_pose_arm1(self.pivot-turn.apply(self.offset),np.roll((turn*self.rest).as_quat(),1))
        self.angle=degrees


perform()
