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
# Sector profile (outer)
sector_pts = [(0, 0), (outer_radius, 0)]
for i in range(1, num_arc_pts + 1):
    angle = i * sector_angle_rad / num_arc_pts
    x = outer_radius * math.cos(angle)
    z = outer_radius * math.sin(angle)
    sector_pts.append((x, z))
sector_pts.append((0, 0))
wp_xz = cq.Workplane("XZ")
sector_profile = wp_xz.polyline(sector_pts).close()
# Sweep path (vertical line in Y)
path_wp = cq.Workplane("XY").center(extrude_rect_center_x, extrude_rect_center_y)
path_wp = path_wp.moveTo(0, -extrude_rect_height / 2).lineTo(0, extrude_rect_height / 2)
rect_path_wire = path_wp.wire().val()
# Sweep sector_profile along path
solid = sector_profile.sweep(rect_path_wire, multisection=False)
# Inner sector profile (for cut)
inner_sector_pts = [(0, 0), (inner_radius, 0)]
for i in range(1, num_arc_pts + 1):
    angle = i * sector_angle_rad / num_arc_pts
    x = inner_radius * math.cos(angle)
    z = inner_radius * math.sin(angle)
    inner_sector_pts.append((x, z))
inner_sector_pts.append((0, 0))
inner_sector_profile = cq.Workplane("XZ").polyline(inner_sector_pts).close()
# Move inner profile to start of sweep path
start_path_point = cq.Vector(
    extrude_rect_center_x,
    extrude_rect_center_y - extrude_rect_height / 2,
    0
)
inner_sector_profile = inner_sector_profile.translate((start_path_point.x, start_path_point.y, start_path_point.z))
# Sweep inner cut
cut_solid = inner_sector_profile.sweep(rect_path_wire, multisection=False)
# Cut and transform
result = solid.cut(cut_solid)
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)
result.val().exportStl("MCTS_with_Const.stl")