import cadquery as cq

# Step 1: Sketch base rectangle on XY plane
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Sketch smaller rectangle on top face, centered
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592

# Select the top face of the base for the next sketch
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")