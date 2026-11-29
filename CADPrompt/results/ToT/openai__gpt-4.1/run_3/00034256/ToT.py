import cadquery as cq

# Dimensions
base_length = 0.75  # length of the U base (x direction)
base_width = 0.3    # width of the U (y direction)
wall_thickness = 0.075  # thickness of U arms
base_height = 0.15  # height of the base
arm_height = 0.45   # total height of bracket arms
cap_extra_width = 0.45  # how much wider the closing rectangle is than the U's width

# Create the base (solid rectangle)
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=(True, True, False))

# Create the two arms (upright walls)
arm_length = wall_thickness
arm_depth = base_width
arm_height = arm_height - base_height

# Left arm
left_arm = (
    cq.Workplane("XY")
    .transformed(offset=(-(base_length/2 - wall_thickness/2), 0, base_height))
    .box(arm_length, arm_depth, arm_height, centered=(True, True, False))
)

# Right arm
right_arm = (
    cq.Workplane("XY")
    .transformed(offset=((base_length/2 - wall_thickness/2), 0, base_height))
    .box(arm_length, arm_depth, arm_height, centered=(True, True, False))
)

# Closing cap (rectangle wider than base_width)
cap_width = base_width + cap_extra_width
cap_length = wall_thickness
cap_height = arm_height
cap_y = 0  # centered
cap_x = 0  # centered
cap_z = base_height  # starts at top of base
cap_offset_x = 0
cap_offset_y = 0
cap_offset_z = base_height
cap_position_x = 0
cap_position_y = 0
cap_position_z = base_height
cap = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, cap_position_z))
    .box(
        cap_length, cap_width, cap_height, centered=(True, True, False))
    .translate((0, 0, 0))
)

# Move the cap to the open end of the U
cap = cap.translate((0, 0, 0))

# The cap should be at x = 0.0, but let's check: The arms are at +/- (base_length/2 - wall_thickness/2)
# So the cap's x offset should be zero, covering the ends of the arms.

# Combine all parts
bracket = base.union(left_arm).union(right_arm).union(cap)

# Export as STL
bracket.val().exportStl("ToT.stl")