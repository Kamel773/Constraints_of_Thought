import cadquery as cq
# Dimensions
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
# Create the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Move to the top face
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox")
# Sketch and extrude the upper tier, centered
result = result.rect(upper_length, upper_width).extrude(upper_height)
# Export the result
result.val().exportStl("MCTS_with_Const.stl")