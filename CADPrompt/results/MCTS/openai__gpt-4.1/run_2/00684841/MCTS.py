import cadquery as cq
import math

# Parameters
theta = math.radians(40)  # sector angle in radians (minor sector)
sector_radius_outer = 0.18
sector_radius_inner = 0.18 - 0.004  # slightly smaller radius for hollowing, e.g. 0.176

# Path rectangle dimensions
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0.0

# Helper: function to make a minor sector (arc + radii)
def make_sector(radius, angle, center=(0, 0)):
    # Make arc
    arc_pts = []
    n_pts = 32  # number of points for arc
    for i in range(n_pts+1):
        a = angle * i / n_pts
        x = center[0] + radius * math.cos(a)
        y = center[1] + radius * math.sin(a)
        arc_pts.append((x, y))
    # Start at center, to arc start, arc, back to center
    pts = [center, arc_pts[0]] + arc_pts[1:] + [center]
    return cq.Workplane("XZ").polyline(pts).close()

# 1. Sketch outer sector on XZ plane
sector_outer = make_sector(sector_radius_outer, theta, center=(0,0))

# 2. Extrude sector along rectangle path (rect on XY, as path)
# Path: rectangle centered at (-0.00375, 0)
rect_path = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_height, forConstruction=True)
    .edges("|Y and >X")  # pick one of the long edges as the path
    .val()
)
# Sweep the sector along the long edge of the rectangle
solid = sector_outer.sweep(rect_path)

# 3. Sketch inner sector (slightly smaller radius)
sector_inner = make_sector(sector_radius_inner, theta, center=(0,0))

# 4. Place the inner sector on the same face as the original (XZ) at the start of the sweep
# Extrude/cut through the object along the same path
# For proper alignment, use the same sweep path
hollow = sector_inner.sweep(rect_path)

# Subtract inner sweep to hollow out
result = solid.cut(hollow)

# 5. Final translation and rotation
# Move to (0.180047, -0.375015, 0) and rotate 180 deg about Z
result = result.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)

# Export STL
result.val().exportStl("MCTS.stl")