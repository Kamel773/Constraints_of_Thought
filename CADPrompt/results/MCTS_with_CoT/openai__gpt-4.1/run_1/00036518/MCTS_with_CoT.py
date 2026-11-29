import cadquery as cq
from math import cos, sin, pi
import numpy as np

cyl_dia = 0.375
cyl_height = 0.691189
cyl_radius = cyl_dia / 2
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)
slice_len_top = 0.208765
angle_top = slice_len_top / cyl_radius
bx = cyl_radius * cos(angle_top)
by = cyl_radius * sin(angle_top)
B = (bx, by, cyl_height)
triangle_pts = [
    (cyl_radius, 0, 0),
    (bx, by, cyl_height),
    (-cyl_radius, 0, 0)
]
def triangle_normal(p1, p2, p3):
    v1 = np.subtract(p2, p1)
    v2 = np.subtract(p3, p1)
    n = np.cross(v1, v2)
    norm = np.linalg.norm(n)
    return n / norm if norm != 0 else n
n = triangle_normal(triangle_pts[0], triangle_pts[1], triangle_pts[2])
if n[2] < 0:
    n = -n
extrude_dist = cyl_dia * 2
proj_pts = [ (p[0], p[1]) for p in triangle_pts ]
triangle_wplane = cq.Workplane("XY").polyline(proj_pts).close().workplane(offset=triangle_pts[0][2])
# CadQuery Workplane.extrude() does not accept 'direction' argument; workaround: extrude along default Z, then rotate
cutting_wedge = (
    cq.Workplane("XY")
    .polyline(proj_pts)
    .close()
    .extrude(extrude_dist, both=True)
)
def get_rotation_angles(normal):
    import math
    nx, ny, nz = normal
    # Vector to rotate from Z+ to (nx, ny, nz)
    # Calculate rotation axis (cross(Z+, n)), and angle
    axis = (-ny, nx, 0)
    axis_len = math.hypot(axis[0], axis[1])
    if axis_len == 0:
        # already Z+
        return 0, 0, 0
    axis = (axis[0]/axis_len, axis[1]/axis_len, 0)
    angle = math.acos(nz)
    angle_deg = math.degrees(angle)
    # Return rotate(angle_deg, axis)
    # But for 2D, if normal is in XZ or YZ, can use rotate on Y or X
    # For general case, use CQ's rotate((0,0,0), axis, angle_deg)
    return axis, angle_deg
axis, angle_deg = get_rotation_angles(tuple(n))
if angle_deg != 0:
    cutting_wedge = cutting_wedge.rotate((0,0,0), axis, angle_deg)
    # The profile is still at z = 0; need to move triangle's base point to original location
    min_z = min(p[2] for p in triangle_pts)
    cutting_wedge = cutting_wedge.translate((0,0,min_z))
result = cylinder.cut(cutting_wedge)
result.val().exportStl("MCTS_with_CoT.stl")