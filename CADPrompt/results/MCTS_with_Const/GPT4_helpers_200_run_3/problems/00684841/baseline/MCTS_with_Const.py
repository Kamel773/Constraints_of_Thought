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

# --- Step 1: Sketch a minor sector (outer) on XZ plane ---
def make_sector_sketch(wp, r):
    p1 = (r * math.sin(sector_angle_rad), r * math.cos(sector_angle_rad))
    p2 = (r * math.sin(sector_angle_rad/2), r * math.cos(sector_angle_rad/2))
    p3 = (r, 0)
    return (
        wp.moveTo(0, 0)
        .radiusArc(p1, r)
        .threePointArc(p2, p3)
        .close()
    )

wp_sector = cq.Workplane("XZ")
sector_sketch = make_sector_sketch(wp_sector, outer_radius)

# --- Step 2: Define path as rectangle on XY plane, centered at (-0.00375, 0) ---
rect_wp = cq.Workplane("XY").center(rect_center_x, rect_center_y).rect(rect_width, rect_length)
rect_edges = rect_wp.edges('|Y').vals()
if not rect_edges:
    rect_edges = rect_wp.edges().vals()
    sweep_path = rect_edges[0]
else:
    sweep_path = rect_edges[0]

# --- Step 3: Sweep the sector along the rectangle path ---
solid = sector_sketch.sweep(sweep_path)

# --- Step 4: Sketch inner sector (same center, slightly smaller radius), on XZ plane ---
wp_inner = cq.Workplane("XZ")
inner_sector_sketch = make_sector_sketch(wp_inner, inner_radius)

# --- Cut: Sweep inner sector along the same path, then cut from solid ---
inner_cut = inner_sector_sketch.sweep(sweep_path)
result = solid.cut(inner_cut)

# --- Final transformation: translate and rotate ---
result = result.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")
