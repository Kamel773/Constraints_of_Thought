import cadquery as cq

# Parameters
base_length = 0.95149
height = 0.15482
thickness = 0.11183

# Calculate coordinates for isosceles triangle (centered at X axis, base on XY plane, base at y=0)
# Base vertices
x0 = -base_length / 2
x1 = base_length / 2
y0 = 0
# Apex vertex
x2 = 0
y2 = height

# Define the triangle points
triangle_pts = [
    (x0, y0),        # left base
    (x1, y0),        # right base
    (x2, y2)         # apex
]

# Sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("MCTS.stl")