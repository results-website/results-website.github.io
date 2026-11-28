import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    brace, brace_q = sample_grasp_pose('dustpan')
    open_gripper_arm0()
    goto_pose_arm0(brace, brace_q, z_approach=0.05)
    close_gripper_arm0()

    tool = 'brush'
    target = 'sweeping area'
    # Demonstration frames 2–178
    work = SurfaceMotion(target, source_half_extent=(0.0401, 0.0756))
    work.draw_stroke([(-0.0092, 0.019), (0.0292, -0.0655), (0.0392, -0.075), (0.0374, -0.0665), (-0.003, -0.0284), (-0.0132, -0.0211), (-0.0382, 0.0193), (-0.0389, 0.0496), (-0.0168, 0.0306), (0.0065, 0.0445), (-0.0192, 0.0466), (-0.0091, 0.0326), (-0.028, 0.0546), (-0.0179, 0.0469), (-0.0401, 0.0756)])
    # Demonstration frames 188–210
    work.draw_stroke([(-0.0061, 0.0128), (0.0097, -0.0331), (0.0171, -0.0461), (-0.0001, -0.008)])
    # Demonstration frames 220–299
    work.draw_stroke([(-0.0202, 0.0115), (-0.0232, 0.0572), (-0.0126, 0.0413), (-0.027, 0.0556), (-0.0161, 0.0452), (-0.0303, 0.0622)])


    # Release after the working hand finishes.
    open_gripper_arm0()


class SurfaceMotion:
    def __init__(self,label,source_half_extent):
        center,quat,size=get_object_pose(label,return_bbox_extent=True)
        self.axes=Rotation.from_quat(np.roll(quat,-1)).as_matrix()
        self.center=center+self.axes[:,2]*(size[2]/2)
        self.scale=min(1.,np.min(np.maximum(size[:2]/2-.008,.003)/np.maximum(source_half_extent,.003)))
        self.down=np.array([0.,1.,0.,0.])

    def move(self,x,y,z):
        goto_pose_arm1(self.center+self.axes@np.array([x*self.scale,y*self.scale,z]),self.down)

    def press_at(self,x,y):
        self.move(x,y,.018)
        self.move(x,y,-.008)
        self.move(x,y,.018)

    def draw_stroke(self,points):
        self.move(*points[0],.025)
        for x,y in points:
            self.move(x,y,-.002)
        self.move(*points[-1],.025)


perform()
