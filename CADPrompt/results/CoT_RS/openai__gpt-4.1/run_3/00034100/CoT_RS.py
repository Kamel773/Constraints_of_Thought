import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_top_offset = 0.146132  # Distance from block top to hole top
slit_width = 0.007895
slit_depth = 0.196132  # Slit goes down this far from the top

# 1. Create the base rectangular block
block = cq.Workplane('XY').box(length, width, height)

# 2. Cut circular hole
# The cylinder's top is offset below the block's top, so its center z is:
hole_cylinder_height = height - hole_top_offset  # Must pass through the block from offset below top to bottom
hole_cylinder_center_z = (height/2) - (hole_cylinder_height/2) + hole_top_offset  # Center of cylinder relative to block center

# Position hole at center of rectangle (XY plane)
block = block.faces('>Z').workplane(centerOption="CenterOfBoundBox") \
    .center(0, 0) \
    .transformed(offset=(0, 0, -hole_top_offset)) \
    .hole(hole_diameter, depth=height - hole_top_offset)

# 3. Cut the slit
# The slit starts at the top of the circular hole and extends to the nearest short edge (width-direction)
# Let's assume the slit is aligned along the Y axis (width direction) and starts at the circle's center
# It should extend from circle center (0,0) to the edge at y = -(width/2)

# Since the slit is very thin, we can use a thin rectangular prism to cut it
# The slit needs to go from the top of the block down slit_depth
slit_length = (width / 2)  # from center to edge
slit_height = slit_depth
slit_center_y = -slit_length / 2  # center between hole and edge

# The slit rectangle is centered on (0, slit_center_y)
# The top face of the slit is aligned with the top of the block
slit = (cq.Workplane('XY')
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
    .extrude(slit_height)
)

# Move the slit to be aligned with the top of the block
slit = slit.translate((0, 0, (height/2) - (slit_height/2)))

# Cut the slit from the block
result = block.cut(slit)

# Export
result.val().exportStl("CoT_RS.stl")