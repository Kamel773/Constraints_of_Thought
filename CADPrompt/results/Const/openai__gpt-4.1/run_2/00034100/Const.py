import cadquery as cq

# Step 1: Create the base rectangular block
length = 0.47368
width = 0.31579
height = 0.75
block = cq.Workplane("XY").box(length, width, height)

# Step 2: Define cylinder (hole) parameters and position
cyl_diameter = 0.196206
cyl_radius = cyl_diameter / 2
hole_offset_from_top = 0.146132
cyl_top_z = height/2 - hole_offset_from_top
cyl_center_z = cyl_top_z - (height + 1) / 2  # ensure enough depth for extrusion

# The cylinder starts above the block and cuts downward through it
total_cut_depth = height + 2  # safe margin
hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cyl_top_z)
    .circle(cyl_radius)
    .extrude(-total_cut_depth)
)

# Step 3: Subtract the cylinder from the block to make the hole
part = block.cut(hole)

# Step 4: Create the thin slit from the top of the circular hole to the nearest short edge (along Y, since width < length)
slit_width = 0.007895
# The slit runs along the Y axis, starting at the top of the hole, ending at the short edge (width direction)
# It is centered on X=0 (block center)
slit_depth = 0.196132
# The slit starts at the hole's outer edge (Y direction), ends at the block's positive Y short edge
y_start = cyl_radius  # from center to edge of hole in +Y
y_end = width / 2     # positive Y short edge
y_length = y_end - y_start
slit_center_y = (y_start + y_end) / 2
# The slit is a thin rectangle, width along X, length along Y, extruded downward
slit = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, y_length)
    .workplane(offset=height/2)  # from top face of block
    .extrude(-slit_depth)
)

# Step 5: Subtract the slit from the part
final = part.cut(slit)

# Export the result
final.val().exportStl("Const.stl")