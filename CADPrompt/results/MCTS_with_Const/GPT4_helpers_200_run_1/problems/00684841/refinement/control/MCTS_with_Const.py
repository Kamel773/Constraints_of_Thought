import cadquery as cq
import math
outer_radius = 0.18
sector_angle_deg = 40
sector_angle_rad = math.radians(sector_angle_deg)
extrude_rect_width = 0.0075
extrude_rect_height = 0.750037
extrude_rect_center_x = -0.00375
extrude_rect_center_y = 0
inner_radius = 0.178
num_arc_pts = 32
# Sector profile (outer) on XZ plane
sector_pts = [(0, 0), (outer_radius, 0)]
for i in range(1, num_arc_pts + 1):
    angle = i * sector_angle_rad / num_arc_pts
    x = outer_radius * math.cos(angle)
    z = outer_radius * math.sin(angle)
    sector_pts.append((x, z))
sector_pts.append((0, 0))
sector_profile = cq.Workplane("XZ").polyline(sector_pts).close()
# Sweep path: rectangle as a wire (centered at extrude_rect_center_x, extrude_rect_center_y)
rect_left = extrude_rect_center_x - extrude_rect_width / 2
rect_right = extrude_rect_center_x + extrude_rect_width / 2
rect_bottom = extrude_rect_center_y - extrude_rect_height / 2
rect_top = extrude_rect_center_y + extrude_rect_height / 2
path_pts = [
    (rect_left, rect_bottom),
    (rect_right, rect_bottom),
    (rect_right, rect_top),
    (rect_left, rect_top),
    (rect_left, rect_bottom)
]
path_wire = cq.Workplane("XY").polyline(path_pts).close().wire().val()
# Sweep the sector along the path
solid = sector_profile.sweep(path_wire, multisection=False)
# Inner sector profile (slightly smaller radius) on XZ plane
inner_sector_pts = [(0, 0), (inner_radius, 0)]
for i in range(1, num_arc_pts + 1):
    angle = i * sector_angle_rad / num_arc_pts
    x = inner_radius * math.cos(angle)
    z = inner_radius * math.sin(angle)
    inner_sector_pts.append((x, z))
inner_sector_pts.append((0, 0))
inner_sector_profile = cq.Workplane("XZ").polyline(inner_sector_pts).close()
# Sweep inner sector along same path
cut_solid = inner_sector_profile.sweep(path_wire, multisection=False)
# Cut to get hollow sector
result = solid.cut(cut_solid)
# Transform: translate and rotate 180 deg about Z
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)
result.val().exportStl("MCTS_with_Const.stl")
