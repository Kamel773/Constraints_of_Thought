import cadquery as cq

# Dimensions
base_length = 0.75  # X direction (length of U)
base_width = 0.3    # Y direction (inside-to-inside width of U)
wall_thickness = 0.075
base_height = 0.15  # Z direction (height of the base)
side_height = 0.45  # Total height of the bracket arms
crossbar_width = base_width + 0.45  # The rectangle closing the open part
crossbar_thickness = wall_thickness

# Construct base block (the bottom of the U)
base = cq.Workplane("XY").box(base_length, base_width + 2*wall_thickness, base_height)

# Construct the two side arms of the U
side_arm = (
    cq.Workplane("XY")
    .transformed(offset=(0, (base_width + wall_thickness)/2, (side_height - base_height)/2 + base_height/2))
    .box(wall_thickness, wall_thickness, side_height - base_height)
)

side_arm2 = (
    cq.Workplane("XY")
    .transformed(offset=(0, -(base_width + wall_thickness)/2, (side_height - base_height)/2 + base_height/2))
    .box(wall_thickness, wall_thickness, side_height - base_height)
)

# Move arms to align with base ends
side_arm = side_arm.translate(((base_length - wall_thickness)/2, 0, 0))
side_arm2 = side_arm2.translate((-(base_length - wall_thickness)/2, 0, 0))

# Construct the crossbar to close the U
crossbar = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, (side_height - crossbar_thickness)/2 + base_height))
    .box(crossbar_thickness, crossbar_width, crossbar_thickness)
)
# Move crossbar to the open end of the U
crossbar = crossbar.translate(((base_length - wall_thickness)/2, 0, 0))

# Combine all parts
bracket = base.union(side_arm).union(side_arm2).union(crossbar)

# Export as STL
bracket.val().exportStl("ToT.stl")