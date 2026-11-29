import cadquery as cq
import math

# Parameters
global_outer_radius = 0.18
global_thickness = 0.003
global_inner_radius = global_outer_radius - global_thickness
sector_angle_deg = 40
sector_angle_rad = math.radians(sector_angle_deg)
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# --- Step 1: Sketch a minor sector (outer) on XZ plane ---
def make_sector_sketch(r):
    arc_pts = [
        (r * math.sin(0), r * math.cos(0)),
        (r * math.sin(sector_angle_rad), r * math.cos(sector_angle_rad))
    ]
    return (
        cq.Workplane("XZ")
        .moveTo(0, 0)
        .radiusArc(arc_pts[1], r)
        .lineTo(0, 0)
        .close()
    )

# Outer sector sketch
sector_sketch = make_sector_sketch(global_outer_radius)

# --- Step 2: Define path as rectangle on XY plane, centered at (-0.00375, 0) ---
# The path is the LONG edge of the rectangle, so we want the edge along Y.
rect = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_length, forConstruction=True)
)
# Pick the edge with the longest length as the path
y_edges = rect.edges("|Y").vals()
if y_edges and abs(y_edges[0].BoundingBox().ylen - rect_length) < 1e-6:
    sweep_path = y_edges[0]
else:
    # Fallback: search all edges for the longest one
    sweep_path = max(rect.edges().vals(), key=lambda e: e.Length())

# --- Step 3: Sweep the sector along the rectangle path ---
solid = sector_sketch.sweep(sweep_path, isFrenet=True)

# --- Step 4: Sketch inner sector (same center, slightly smaller radius), on XZ plane ---
inner_sector_sketch = make_sector_sketch(global_inner_radius)

# --- Step 5: Sweep inner sector along the same path, then cut from solid ---
inner_cut = inner_sector_sketch.sweep(sweep_path, isFrenet=True)
result = solid.cut(inner_cut)

# --- Step 6: Translate and rotate the final object ---
# Translate to (0.180047, -0.375015, 0)
# Rotate 180 deg around Z (about (0,0,0))
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)

# Export
result.val().exportStl("MCTS_with_Const.stl")
