import cadquery as cq

# Step 1: Create the rectangular block
length = 0.47368
width = 0.31579
height = 0.75
block = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Step 2: Position cylinder above midpoint, its top 0.146132 units below top of block
cyl_diameter = 0.196206
cyl_radius = cyl_diameter / 2
cyl_top_offset = 0.146132
cyl_top_z = height - cyl_top_offset  # z of cylinder's top face
# Cylinder needs to reach from its top face down through the block
cyl_height = cyl_top_z  # Ensure it reaches from its top to bottom of block
# Its center is at (0, 0), and top at cyl_top_z, so base at (cyl_top_z - cyl_height) = 0
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cyl_top_z)
    .circle(cyl_radius)
    .extrude(-cyl_height)
)

# Step 3: Cut the cylinder through-hole
block = block.cut(cylinder)

# Step 4: Create the thin slit
slit_width = 0.007895
slit_height = 0.196132
# The slit starts at the edge of the circular hole (distance from center to edge is cyl_radius),
# and extends to the nearest short edge of the rectangle (width/2).
# The length of the slit is from edge of hole to edge of block along +Y (since width is shorter than length)
# We'll make the slit go from the edge of the hole to the +Y edge.
slit_start_y = cyl_radius  # start at top edge of hole
slit_end_y = width/2       # edge of rectangle
slit_length = slit_end_y - slit_start_y
slit_x = 0
slit_y = (slit_start_y + slit_end_y) / 2  # center of slit in Y
slit_z = height - slit_height / 2  # slit top aligned with block top
slit = (
    cq.Workplane("XY")
    .center(slit_x, slit_y)
    .workplane(offset=slit_z)
    .box(slit_width, slit_length, slit_height, centered=(True, True, True))
)

# Step 5: Cut the slit through the block
block = block.cut(slit)

# Export (as per instructions)
block.val().exportStl("Const.stl")