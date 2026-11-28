import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'cola bottle'
    target = 'gray cup'
    # Demonstration frames 0–17
    grasp, q = sample_grasp_pose(tool)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.06)
    close_gripper()
    # Demonstration frames 17–17
    mouth, _, _ = get_object_pose("rim of " + tool, return_bbox_extent=True)
    receiver, _, size = get_object_pose("rim of " + target, return_bbox_extent=True)
    pour = PourMotion(grasp, q, mouth, receiver, size)
    pour.lift_and_position()
    # Demonstration frames 17–143
    pour.tilt_to(degrees=61.8)
    # Demonstration frames 143–159
    pour.tilt_to(degrees=9.5)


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
        goto_pose(self.grasp+[0.,0.,max(.09,p[2]-self.grasp[2])],self.q)
        goto_pose(p,self.q)

    def tilt_to(self,degrees):
        # Rotate about the vessel mouth so it stays over the receiver.
        steps=max(1,int(np.ceil(abs(degrees-self.angle)/14)))
        for angle in np.linspace(self.angle,degrees,steps+1)[1:]:
            turn=Rotation.from_rotvec(self.axis*np.deg2rad(angle))
            goto_pose(self.pivot-turn.apply(self.offset),np.roll((turn*self.rest).as_quat(),1))
        self.angle=degrees


perform()
