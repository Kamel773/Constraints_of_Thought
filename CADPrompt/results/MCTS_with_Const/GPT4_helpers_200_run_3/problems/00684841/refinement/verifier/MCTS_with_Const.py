import cadquery as cq
import math

outer_radius = 0.18
thickness = 0.003
inner_radius = outer_radius - thickness
sector_angle_deg = 40
sector_angle_rad = math.radians(sector_angle_deg)
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

def make_sector_sketch(wp, r):
    start_angle = 0
    end_angle = sector_angle_deg
    start_point = (r * math.sin(math.radians(start_angle)), r * math.cos(math.radians(start_angle)))
    end_point = (r * math.sin(math.radians(end_angle)), r * math.cos(math.radians(end_angle)))
    return (
        wp.moveTo(0, 0)
          .lineTo(start_point[0], start_point[1])
          .radiusArc(end_point, r)
          .lineTo(0, 0)
          .close()
    )

wp_sector = cq.Workplane("XZ")
sector_sketch = make_sector_sketch(wp_sector, outer_radius)

rect_wp = cq.Workplane("XY").center(rect_center_x, rect_center_y).rect(rect_width, rect_length)
rect_profile = rect_wp.val()
rect_edges = rect_wp.edges().vals()
# Choose the long edge of the rectangle along which to sweep
# The two long edges are parallel to Y, so select one with largest Y-span
rect_edge = max(rect_edges, key=lambda e: e.Length())
sweep_path = rect_edge

solid = sector_sketch.sweep(sweep_path, multisection=False)

wp_inner = cq.Workplane("XZ")
inner_sector_sketch = make_sector_sketch(wp_inner, inner_radius)
inner_cut = inner_sector_sketch.sweep(sweep_path, multisection=False)

result = solid.cut(inner_cut)

result = result.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")
