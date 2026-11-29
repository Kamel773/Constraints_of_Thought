import cadquery as cq

# Trapezium dimensions
base_length = 0.3      # bottom base length
top_length = 0.225     # top base length
height = 0.1875        # trapezium height
extrude_length = 0.75  # prism extrusion length

# Calculate x positions for bottom and top bases (centered at origin)
bx0 = -base_length / 2  # left of bottom base
bx1 = base_length / 2   # right of bottom base
tx0 = -top_length / 2   # left of top base
tx1 = top_length / 2    # right of top base

y0 = -height / 2        # bottom base y-coordinate
y1 = height / 2         # top base y-coordinate

# Define the 2D trapezium profile as a polyline (start at bottom-left, go counterclockwise)
points = [
    (bx0, y0),  # bottom left
    (bx1, y0),  # bottom right
    (tx1, y1),  # top right
    (tx0, y1),  # top left
]

# Create the prism
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_length, both=False)
)

# Export as STL
result.val().exportStl("CoT.stl")
