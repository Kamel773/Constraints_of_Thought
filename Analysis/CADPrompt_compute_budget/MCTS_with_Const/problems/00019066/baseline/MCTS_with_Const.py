import cadquery as cq

# Base rectangle dimensions
base_length = 0.345
base_width = 0.0024
base_thickness = 0.003  # Minimal thickness for 'marginally extruded'

# Rod dimensions
rod_width = 0.00375  # x direction
rod_depth = 0.0075   # y direction
rod_height = 0.75    # z direction (vertical)

# Create the base rectangle
base = cq.Workplane('XY').box(base_length, base_width, base_thickness, centered=(True, True, False))

# The base is extruded upwards from z=0 to z=base_thickness

# Place the rod at one corner of the base so it does not extend beyond the base in x or y
# Let's use the (-x, -y) corner
rod_origin_x = -base_length/2 + rod_width/2
rod_origin_y = -base_width/2 + rod_depth/2
rod_origin_z = base_thickness  # Place rod on top of the base

rod = (
    cq.Workplane('XY')
    .transformed(offset=(rod_origin_x, rod_origin_y, rod_origin_z))
    .box(rod_width, rod_depth, rod_height, centered=(True, True, False))
)

# Combine base and rod
result = base.union(rod)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
