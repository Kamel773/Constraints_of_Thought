import cadquery as cq
from math import isclose
star_pts = [
    (0.0, 0.07722659),
    (0.01489577, 0.03904715),
    (0.07129721, 0.03904715),
    (0.01778815, 0.01070181),
    (0.05105054, -0.0378901),
    (0.0, -0.0083879),
    (-0.0539429, -0.03470857),
    (-0.02183747, 0.006074),
    (-0.07071871, 0.02429601),
    (-0.01865585, 0.036444),
    (0.0, 0.0772265)
]
first_pt = star_pts[0]
last_pt = star_pts[-1]
if isclose(first_pt[0], last_pt[0], abs_tol=1e-7) and isclose(first_pt[1], last_pt[1], abs_tol=1e-7):
    star_pts = star_pts[:-1]
wp = cq.Workplane("XY").polyline(star_pts).close()
star_3d = wp.extrude(0.0634998086654784)
scale_factor = 9.711714302145034
bbox = star_3d.val().BoundingBox()
center_x = (bbox.xmin + bbox.xmax) / 2.0
center_y = (bbox.ymin + bbox.ymax) / 2.0
center_z = (bbox.zmin + bbox.zmax) / 2.0
from cadquery.occ_impl.shapes import Matrix
# Translate to origin
from cadquery import Vector, Location
translate_to_origin = Location(Vector(-center_x, -center_y, -center_z))
# Scale matrix (Matrix() expects a 4x4 scaling on the diagonal)
m = Matrix(
    scale_factor, 0, 0, 0,
    0, scale_factor, 0, 0,
    0, 0, scale_factor, 0,
    0, 0, 0, 1
)
translate_back = Location(Vector(center_x, center_y, center_z))
solid = star_3d.val().located(translate_to_origin).transformGeometry(m).located(translate_back)
result = cq.Workplane("XY").newObject([solid])
result.val().exportStl("MCTS_with_Const.stl")