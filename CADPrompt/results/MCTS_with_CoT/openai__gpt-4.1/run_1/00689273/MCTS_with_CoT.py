import cadquery as cq

# Cylinder parameters
cyl_diameter = 0.651607
cyl_height = 0.325804

# Mouthpiece (rectangular block) parameters
block_width = 0.201998   # along X
block_height = 0.065161  # along Z
block_length = 0.839006  # along Y (outward from cylinder)

# Build the cylinder (main body)
whistle = cq.Workplane('XY').circle(cyl_diameter/2).extrude(cyl_height)

# Positioning the block (mouthpiece)
# Centered along X, on the top face (Z = cyl_height),
# Centered along Y (aligned with cylinder center), but protruding out (block_length > cyl_diameter)
# Slightly raised above the top surface: for precise placement, raise by 0.5*block_height
block_offset_z = cyl_height + 0.5*block_height
block_offset_y = 0  # Centered
block_offset_x = 0  # Centered
block_pos = (block_offset_x, block_offset_y, block_offset_z)

whistle = whistle.union(
    cq.Workplane('XY')
    .box(block_width, block_length, block_height)
    .translate((
        0,
        (cyl_diameter/2) + (block_length/2) - 0.01,  # slight margin for protrusion
        block_offset_z
    ))
)

# Cut a circular hole for the air passage
# Let's place the hole near the mouthpiece, slightly below the block, and near the top edge of the cylinder.
hole_diameter = 0.18 * cyl_diameter
hole_offset_z = cyl_height * 0.80  # 80% up (just below the top)
hole_offset_y = (cyl_diameter/2) * 0.85  # close to the front edge (where block protrudes)
hole_offset_x = 0  # Centered

whistle = whistle.cut(
    cq.Workplane('XY')
    .workplane(offset=hole_offset_z)
    .center(hole_offset_x, hole_offset_y)
    .circle(hole_diameter / 2)
    .extrude(-cyl_height * 0.7)
)

whistle.val().exportStl("MCTS_with_CoT.stl")