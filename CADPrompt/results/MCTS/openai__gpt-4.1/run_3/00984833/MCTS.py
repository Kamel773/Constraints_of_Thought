import cadquery as cq

# Dimensions for the base rectangle
base_length = 0.475652
base_width = 0.049547
base_height = 0.317101

# Dimensions for the top rectangle
top_length = 0.475652
top_width = 0.198188
top_height = 0.317101

# Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create the top rectangular prism, centered and placed on top of the base
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(top_length, top_width)
    .extrude(top_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")