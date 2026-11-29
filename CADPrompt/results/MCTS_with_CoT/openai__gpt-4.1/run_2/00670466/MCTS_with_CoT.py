import cadquery as cq
import math
# Triangle parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445
# Calculate triangle points
x0 = -base / 2
x1 = base / 2
y0 = 0
y2 = height
# Vertices: left base, right base, apex
pt1 = (x0, y0)
pt2 = (x1, y0)
pt3 = (0, y2)
# Sketch triangle
tri = (
    cq.Workplane("XY")
    .polyline([pt1, pt2, pt3, pt1])
    .close()
    .extrude(extrude_height)
)
# Find vertical edges (parallel to Z), collect their indices
edges = tri.edges("|Z")
# Apply fillet to vertical edges
# Use a reasonable fillet radius (smaller than half the prism thickness)
fillet_radius = min(base, height, extrude_height) * 0.1
result = tri.edges("|Z").fillet(fillet_radius)
# Export
result.val().exportStl("MCTS_with_CoT.stl")