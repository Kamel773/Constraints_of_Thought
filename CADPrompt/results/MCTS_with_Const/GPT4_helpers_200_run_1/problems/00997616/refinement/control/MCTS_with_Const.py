import cadquery as cq
from math import radians

rect_width = 1.30586
rect_height = 0.616516
tri_total_height = 1.25576
extrude_height = 0.023051
cut_tri_base = 0.019678
cut_tri_height = 0.101205

# Define main pentagon outline points (rectangle + top triangle)
bl = (0, 0)
br = (rect_width, 0)
tl = (0, rect_height)
tr = (rect_width, rect_height)
apex = (rect_width / 2, tri_total_height)
pentagon_pts = [bl, br, tr, apex, tl]

# Small cut triangles at bottom corners
bl_cut_pts = [
    bl,
    (bl[0] + cut_tri_base, bl[1]),
    (bl[0], bl[1] + cut_tri_height)
]
br_cut_pts = [
    br,
    (br[0] - cut_tri_base, br[1]),
    (br[0], br[1] + cut_tri_height)
]

wp = cq.Workplane("XY")
profile = wp.polyline(pentagon_pts).close().extrude(extrude_height)
profile = profile.cut(
    cq.Workplane("XY").polyline(bl_cut_pts).close().extrude(extrude_height * 2)
)
profile = profile.cut(
    cq.Workplane("XY").polyline(br_cut_pts).close().extrude(extrude_height * 2)
)
solid = profile
# Rotate -90 deg about Z
solid = solid.rotate((0, 0, 0), (0, 0, 1), -90)
# Move center to (0.605354, -0.75, 0)
bbox = solid.val().BoundingBox()
center_after_rot = bbox.center
final_center = (0.605354, -0.75, 0)
dx = final_center[0] - center_after_rot.x
dy = final_center[1] - center_after_rot.y
dz = final_center[2] - center_after_rot.z
result = solid.translate((dx, dy, dz))
result.val().exportStl("MCTS_with_Const.stl")
