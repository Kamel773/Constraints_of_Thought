import cadquery as cq
import math

# Triangle parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445

# To have base angles close to 90 degrees, the apex angle is very small.
# Place base along X-axis, centered at (0, 0)
x0 = -base / 2
x1 = base / 2
y_base = 0
x_apex = 0
y_apex = height

# Points of the triangle
pts = [
    (x0, y_base),     # Left base
    (x1, y_base),     # Right base
    (x_apex, y_apex)  # Apex
]

# Sketch the triangle
triangle = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
)

# Extrude
solid = triangle.extrude(extrude_height)

# Fillet the three vertical edges
# Select only the three vertical edges: those parallel to Z, which are at the triangle's perimeter
vertical_edges = solid.edges("|Z and >Y or <Y")
# Apply a small fillet to avoid distorting the small part
filleted = solid.edges("|Z").fillet(0.01)

# Export
filleted.val().exportStl("MCTS_with_CoT.stl")