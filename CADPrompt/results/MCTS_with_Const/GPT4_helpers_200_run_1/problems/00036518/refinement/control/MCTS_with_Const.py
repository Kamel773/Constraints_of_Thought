import cadquery as cq
import math
import numpy as np

diameter = 0.375
radius = diameter / 2
height = 0.691189
chord_top = 0.208765

# Create the base cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# Calculate key points for the cutting plane
# pt1 and pt2: endpoints of the chord on the top face
y_top = math.sqrt(radius**2 - (chord_top/2)**2)
pt1 = (-chord_top/2, y_top, height)
pt2 = (chord_top/2, y_top, height)
# pt3: a point at the base on the cylinder edge (x=radius, y=0, z=0)
pt3 = (radius, 0, 0)

# Compute the normal of the cutting plane
def three_pts_plane(p1, p2, p3):
    v1 = np.array(p2) - np.array(p1)
    v2 = np.array(p3) - np.array(p1)
    n = np.cross(v1, v2)
    n = n / np.linalg.norm(n)
    return n

plane_normal = three_pts_plane(pt1, pt2, pt3)
plane_point = pt1
z_axis = np.array([0,0,1])
if np.allclose(plane_normal, z_axis):
    rot_axis = (1,0,0)
    rot_angle = 0
else:
    rot_axis = np.cross(z_axis, plane_normal)
    rot_axis_len = np.linalg.norm(rot_axis)
    if rot_axis_len < 1e-9:
        rot_axis = (1,0,0)
    else:
        rot_axis = (rot_axis/rot_axis_len).tolist()
    rot_angle = math.acos(np.clip(np.dot(z_axis, plane_normal), -1.0, 1.0))
rot_angle_deg = math.degrees(rot_angle)

# Create a cutting box larger than the cylinder
box_size = diameter * 2
plane_shift = (plane_point[0], plane_point[1], plane_point[2] - height)

cut_box = (
    cq.Workplane("XY")
    .box(box_size, box_size, height*2, centered=(True, True, False))
    .translate((0,0,height))
    .rotate((0,0,0), rot_axis, rot_angle_deg)
    .translate(plane_shift)
)

# Slice away one third of the cylinder using the angled cutting box
result = cyl.cut(cut_box)

result.val().exportStl("MCTS_with_Const.stl")
