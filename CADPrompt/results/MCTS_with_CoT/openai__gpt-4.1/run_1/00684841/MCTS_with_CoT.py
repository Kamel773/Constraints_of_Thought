import cadquery as cq
import math
outer_radius = 0.18
sector_angle_deg = 60
sector_angle_rad = math.radians(sector_angle_deg)
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0
inner_radius = 0.177
segments = 32
sector_pts = []
for i in range(segments + 1):
    angle = sector_angle_rad * i / segments
    x = outer_radius * math.sin(angle)
    z = outer_radius * math.cos(angle)
    sector_pts.append((x, z))
sector_pts.append((0, 0))
sketch = cq.Workplane("XZ").polyline(sector_pts).close()
rect_wplane = cq.Workplane("XY").center(rect_center_x, rect_center_y).rect(rect_width, rect_length, centered=True)
rect_edges = list(rect_wplane.val().edges())
rect_path = rect_edges[1]
solid = sketch.sweep(rect_path, multisection=False)
inner_sector_pts = []
for i in range(segments + 1):
    angle = sector_angle_rad * i / segments
    x = inner_radius * math.sin(angle)
    z = inner_radius * math.cos(angle)
    inner_sector_pts.append((x, z))
inner_sector_pts.append((0, 0))
inner_sketch = cq.Workplane("XZ").polyline(inner_sector_pts).close()
inner_solid = inner_sketch.sweep(rect_path, multisection=False)
final = solid.cut(inner_solid)
final = final.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)
final.val().exportStl("MCTS_with_CoT.stl")