import cadquery as cq

# Dimensions
cyl_diameter = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006

# Create the main cylinder (the body of the whistle)
whistle = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# The rectangular block sits on top, centered, and extends beyond the cylinder's curved surface.
# Center the block along X and Y, and position it atop the cylinder with a slight margin above.
block_x = 0  # Centered
block_y = 0  # Centered
# Place the block so its bottom just touches or is slightly above the top of the cylinder
block_z = cyl_height + 0.01 * cyl_height  # 1% margin above the cylinder's top

# The block is longer than the cylinder, so it should be centered along the Y axis, extending outwards from the side.
# Shift the block so its center aligns with the center of the cylinder, and it extrudes in +Y direction
# (i.e., like a whistle mouthpiece)
block_offset_y = (cyl_diameter / 2)  # Start at the edge
block_center_y = block_offset_y + (block_length / 2) - (cyl_diameter / 2)

# Add the rectangular block
total = (
    whistle.union(
        cq.Workplane("XY")
        .box(
            block_width,
            block_length,
            block_height,
            centered=(True, False, False)
        )
        .translate((block_x, block_center_y, block_z + block_height / 2))
    )
)

# Export to STL
total.val().exportStl("ToT.stl")