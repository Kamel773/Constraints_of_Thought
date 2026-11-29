import cadquery as cq
# The checker was UNVERIFIED for the base dimensions. Per the request, the base must be 1.5 x 0.153061 x 0.918367 units, and the upper tier must be 1.43878 x 0.841837 x 0.229592, centered on top.

# Dimensions
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592

# Create the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Move to the top face and center the workplane
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox")

# Sketch and extrude the upper tier, centered on the base
result = result.rect(upper_length, upper_width).extrude(upper_height)

# Export the result
result.val().exportStl("MCTS_with_Const.stl")
