import cadquery as cq

# Parameters
length = 0.21429  # X direction
width = 0.75     # Y direction
height = 0.21429 # Z direction
hole_diam = 0.05371
hole_edge_pad = 0.048699

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate positions for the two holes (along X, centered along Y)
hole_y = 0  # centered along width (Y)
hole1_x = -length/2 + hole_edge_pad
hole2_x =  length/2 - hole_edge_pad

# Add the two holes from the top face
result = (
    result.faces("+Z")
    .workplane()
    .pushPoints([(hole1_x, hole_y), (hole2_x, hole_y)])
    .hole(hole_diam)
)

# Export as STL
result.val().exportStl("MCTS.stl")