import cadquery as cq

# Base square dimensions
base_length = 1.5
base_height = 0.023438
margin = 0.05625
# Top square dimensions
small_length = base_length - 2 * margin

# Create the base square and extrude
result = (
    cq.Workplane("XY")
    .rect(base_length, base_length)
    .extrude(base_height)
)

# Create the smaller square, centered on top, and extrude
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(small_length, small_length)
    .extrude(base_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")