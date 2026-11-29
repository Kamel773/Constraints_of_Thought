import cadquery as cq

# Dimensions
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_padding = 0.048699

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole center positions along X (length)
hole_x1 = -length / 2 + edge_padding
hole_x2 = length / 2 - edge_padding
# The Y (width) position is centered
hole_y = 0

# Add the two cylindrical holes
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)])
    .hole(hole_dia)
)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")