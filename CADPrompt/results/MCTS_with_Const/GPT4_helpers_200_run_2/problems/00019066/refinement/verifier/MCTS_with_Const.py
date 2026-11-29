import cadquery as cq
# The checker was correct: the base rectangle's dimensions were swapped with the rod's. Fixing base and rod geometry per the original request.
# Base rectangle dimensions
length = 0.345    # along X
width = 0.0024    # along Y
base_height = 0.001  # thin base, along Z
# Rod dimensions
rod_x = 0.00375   # X (width)
rod_y = 0.0075    # Y (depth)
rod_z = 0.75      # Z (height, vertical)
# Create base
base = cq.Workplane('XY').box(length, width, base_height)
# Place rod at (min X, min Y) corner, on top of base
rod_x_pos = -length/2 + rod_x/2
rod_y_pos = -width/2 + rod_y/2
rod_z_pos = base_height/2 + rod_z/2
rod = cq.Workplane('XY').transformed(offset=(rod_x_pos, rod_y_pos, rod_z_pos)).box(rod_x, rod_y, rod_z)
result = base.union(rod)
result.val().exportStl("MCTS_with_Const.stl")
