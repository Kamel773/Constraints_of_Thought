import cadquery as cq

# Step 1: Sketch base rectangle on XY plane
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

top_length = 1.43878
top_width = 0.841837  # This is actually the 'height' of the upper rectangle, so this is Y-dimension
upper_tier_height = 0.229592

# Create the base
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 3: Sketch the upper (smaller) rectangle centered on top face
# Note: The top face is at Z = base_height
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(top_length, top_width)
    .extrude(upper_tier_height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")