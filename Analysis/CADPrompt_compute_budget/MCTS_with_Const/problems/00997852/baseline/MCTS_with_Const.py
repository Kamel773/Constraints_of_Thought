import cadquery as cq
# Base rectangle dimensions
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
# Top tier rectangle dimensions
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
# Create the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Move to top face of base
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox")
# Sketch and extrude the upper, centered tier
result = result.center(0, 0).rect(upper_length, upper_width).extrude(upper_height)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")