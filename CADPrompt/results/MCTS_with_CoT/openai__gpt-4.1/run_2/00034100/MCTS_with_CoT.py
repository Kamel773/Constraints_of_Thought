import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_offset_from_top = 0.146132
slit_width = 0.007895
slit_depth = 0.196132

# Step 1: Create the rectangular block
result = cq.Workplane('XY').box(length, width, height)

# Step 2: Cut the circular hole
# The top of the hole is hole_offset_from_top below the block's top surface
hole_top_z = height / 2 - hole_offset_from_top
hole_height = height - hole_offset_from_top
hole_extrude_depth = hole_height
# Position cylinder so its top is hole_top_z, and cut downward
result = result.faces('>Z').workplane(centerOption="CenterOfMass").center(0,0).transformed(offset=(0,0,-hole_offset_from_top)).hole(hole_diameter, depth=hole_extrude_depth)

# Step 3: Cut the slit
# The slit starts at the top face, at the tangent point of the hole, and extends toward the nearest short edge (width direction)
# Since width < length, the slit will go toward the Y+ edge
# The slit depth is from the top surface downward (along -Z) to slit_depth
# The slit is a thin rectangle: width = slit_width, length = from hole edge to block edge
# X coordinate remains at 0 (center), Y coordinate is at (hole_radius)
slit_length = (width / 2) - hole_radius

slit_start_y = hole_radius
slit_end_y = width / 2
slit_center_y = (slit_start_y + slit_end_y) / 2
slit_center_x = 0
slit_center_z = height / 2 - slit_depth / 2

# The slit rectangle profile is drawn on the top face, then extruded downward to slit_depth
result = result.faces('>Z').workplane(centerOption="CenterOfMass").center(slit_center_x, slit_center_y).rect(slit_width, slit_length).extrude(-slit_depth)

# Export the result
result.val().exportStl("MCTS_with_CoT.stl")