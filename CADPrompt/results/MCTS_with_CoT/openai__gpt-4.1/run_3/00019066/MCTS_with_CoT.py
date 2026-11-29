import cadquery as cq
# Step 1: Create base rectangle
base_length = 0.345
base_width = 0.0024
base_thickness = 0.001  # minimal thickness for extrusion
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)
# Step 3: Create rod profile at one corner
rod_width = 0.00375
rod_height = 0.75  # this is the vertical dimension (upwards)
rod_depth = 0.0075
# Place the rod at one corner of the base
# Corner: use the (base_length/2, base_width/2) corner
rod_x = base_length / 2 - rod_width / 2
rod_y = base_width / 2 - rod_depth / 2
rod_z = base_thickness  # on top of the base
rod = (
    cq.Workplane('XY')
    .workplane(offset=rod_z)
    .transformed(offset=(rod_x, rod_y, 0))
    .box(rod_width, rod_depth, rod_height)
)
# Combine base and rod
result = result.union(rod)
result.val().exportStl("MCTS_with_CoT.stl")