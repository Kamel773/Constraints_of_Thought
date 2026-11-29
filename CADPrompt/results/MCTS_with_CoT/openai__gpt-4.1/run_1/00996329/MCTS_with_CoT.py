import cadquery as cq

# Dimensions
width = 0.333333
height = 0.083333
length = 0.666667
thickness = 0.083333
fillet_radius = 0.01

# Create the L-shaped 2D profile
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(width, 0)
    .lineTo(width, thickness)
    .lineTo(thickness, thickness)
    .lineTo(thickness, length)
    .lineTo(0, length)
    .close()
)

# Extrude the L-shape to form the bracket
bracket = sketch.extrude(height)

# Fillet outer edges
# Find all edges on the outer perimeter (not touching the XY plane)
outer_edges = (
    bracket.edges()
    .filter(lambda e: (abs(e.startPoint().z - height) < 1e-6 or abs(e.startPoint().z) < 1e-6) == False)
    .filter(lambda e: not any(abs(coord) < 1e-7 for coord in e.startPoint().toTuple()))
)
result = bracket.edges("|Z or <Z").fillet(fillet_radius)

result.val().exportStl("MCTS_with_CoT.stl")