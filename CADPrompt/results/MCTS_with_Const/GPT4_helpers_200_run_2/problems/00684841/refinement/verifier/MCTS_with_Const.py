import cadquery as cq
import math
outer_radius = 0.18
thickness = 0.003
inner_radius = outer_radius - thickness
sector_angle = 42
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0
def sector_sketch(wp, radius):
    theta_rad = math.radians(sector_angle)
    wp = wp.moveTo(radius, 0)
    arc_x = radius * math.cos(theta_rad)
    arc_z = radius * math.sin(theta_rad)
    wp = wp.radiusArc((arc_x, arc_z), -radius)
    wp = wp.lineTo(0, 0)
    wp = wp.close()
    return wp
outer_profile = sector_sketch(cq.Workplane("XZ"), outer_radius)
rect_path = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_height, centered=True)
)
path_wire = rect_path.wires().val()
outer_solid = outer_profile.sweep(path_wire, isFrenet=True)
inner_profile = sector_sketch(cq.Workplane("XZ"), inner_radius)
inner_solid = inner_profile.sweep(path_wire, isFrenet=True)
hollow_sector = outer_solid.cut(inner_solid)
result = hollow_sector.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)
result.val().exportStl("MCTS_with_Const.stl")