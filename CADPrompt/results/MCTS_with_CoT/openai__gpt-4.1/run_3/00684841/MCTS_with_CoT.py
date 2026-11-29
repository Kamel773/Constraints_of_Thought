import cadquery as cq
import math
outer_radius = 0.18
thickness = 0.003
inner_radius = outer_radius - thickness
sector_angle_deg = 40
sector_angle_rad = math.radians(sector_angle_deg)
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0
sector_pts = [
    (outer_radius * math.cos(0), outer_radius * math.sin(0)),
    (outer_radius * math.cos(sector_angle_rad), outer_radius * math.sin(sector_angle_rad)),
    (0, 0)
]
wp_sector = cq.Workplane("XZ").moveTo(sector_pts[0][0], sector_pts[0][1])
wp_sector = wp_sector.radiusArc((sector_pts[1][0], sector_pts[1][1]), outer_radius)
wp_sector = wp_sector.lineTo(0, 0)
wp_sector = wp_sector.close()
sector_profile = wp_sector
rect_wire = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_height)
    .wire()
)
vertical_edges = [e for e in rect_wire.val().Edges() if abs(e.startPoint().x - e.endPoint().x) < 1e-6]
main_path_edge = None
max_len = 0
for e in vertical_edges:
    l = e.Length()
    if l > max_len:
        max_len = l
        main_path_edge = e
path = cq.Workplane("XY").newObject([main_path_edge])
solid = sector_profile.sweep(path, multisection=False, isFrenet=True)
inner_sector_pts = [
    (inner_radius * math.cos(0), inner_radius * math.sin(0)),
    (inner_radius * math.cos(sector_angle_rad), inner_radius * math.sin(sector_angle_rad)),
    (0, 0)
]
wp_inner_sector = cq.Workplane("XZ").moveTo(inner_sector_pts[0][0], inner_sector_pts[0][1])
wp_inner_sector = wp_inner_sector.radiusArc((inner_sector_pts[1][0], inner_sector_pts[1][1]), inner_radius)
wp_inner_sector = wp_inner_sector.lineTo(0, 0)
wp_inner_sector = wp_inner_sector.close()
inner_solid = wp_inner_sector.sweep(path, multisection=False, isFrenet=True)
hollow_sector = solid.cut(inner_solid)
final_obj = hollow_sector.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)
final_obj.val().exportStl("MCTS_with_CoT.stl")