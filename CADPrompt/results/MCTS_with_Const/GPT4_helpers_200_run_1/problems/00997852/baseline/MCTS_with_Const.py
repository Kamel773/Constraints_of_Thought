import cadquery as cq
# Dimensions for the base
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
# Dimensions for the upper tier
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
# Create the base box, centered at origin
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Move to the top face of the base
result = result.workplane(offset=base_height/2)
# Centered rectangle for the upper tier, then extrude upwards
result = result.center(0, 0).rect(upper_length, upper_width).extrude(upper_height)
result.val().exportStl("MCTS_with_Const.stl")