import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
cyl_dia = 0.196206
cyl_radius = cyl_dia / 2
cyl_top_offset = 0.146132  # Distance from top surface to top of cylinder
slit_width = 0.007895
slit_depth = 0.196132  # Slit depth from top

# Step 1: Create the rectangular block
block = cq.Workplane("XY").box(length, width, height)

# Step 2: Position the cylinder and cut the hole
# The cylinder's top is 0.146132 units below the top surface, so it starts at (height/2 - 0.146132) in local Z
cyl_extrude = height - cyl_top_offset  # Amount to extrude down through the block
cyl_center_z = height/2 - cyl_top_offset  # Z position of cylinder's top surface relative to block center

top_face_z = height/2
cyl_top_z = top_face_z - cyl_top_offset

hole = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .transformed(offset=(0, 0, -cyl_top_offset))
    .circle(cyl_radius)
    .extrude(-cyl_extrude, combine=False)
)
block = block.cut(hole)

# Step 3: Create the thin slit
# The slit starts at the top surface, extends down by slit_depth, is as wide as slit_width, and runs from the center of the hole to the nearest short edge
# We'll make the slit a thin box, aligned with the cylinder's center, extending from the hole's center to the short edge
# The short edge runs along the Y axis, so the slit runs along the Y axis
# Place the slit so its inner edge aligns with the center of the hole, and the outer edge reaches the positive Y edge
slit_length = (width / 2) - cyl_radius  # from hole center to short edge
slit_center_y = cyl_radius + slit_length / 2  # center of the slit in Y

slit = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

# Move the slit up so its top face is flush with the block's top face
slit = slit.translate((0, 0, height/2))

block = block.cut(slit)

# Export the final model
block.val().exportStl("CoT_RS.stl")
