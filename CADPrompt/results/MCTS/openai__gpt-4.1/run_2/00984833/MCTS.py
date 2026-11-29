import cadquery as cq

# Dimensions
total_length = 0.475652
base_width = 0.049547
base_height = 0.317101
top_width = 0.198188

# Create the base rectangle and extrude it
result = (
    cq.Workplane("XY")
    .rect(total_length, base_width)
    .extrude(base_height)
)

# Create the top rectangle, centered, and extrude it on top of the base
result = (
    result
    .faces("+Z")
    .workplane(centerOption='CenterOfBoundBox')
    .rect(total_length, top_width)
    .extrude(base_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")