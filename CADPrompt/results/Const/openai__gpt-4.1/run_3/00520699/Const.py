import cadquery as cq

# Dimensions
bulb_diameter = 0.15
bulb_height = 0.0375
stem_length = 0.691425
stem_width = 0.093715
stem_height = 0.02625

# Step 1 & 2: Create the bulb (cylinder)
bulb = (
    cq.Workplane("XY")
    .circle(bulb_diameter / 2)
    .extrude(bulb_height)
)

# Step 3: Create the rectangle (sketch for stem) on top of the bulb
# The rectangle's width is centered on Y, and its bottom edge is tangent to the top of the bulb
# The origin of the bulb is at (0,0,0), the top face is at Z = bulb_height
# Place rectangle so its center is at (stem_length/2, 0), so it extends from the edge of the circle
# The bulb's top edge along X is at +bulb_diameter/2
stem_offset_x = bulb_diameter / 2
stem_center_x = stem_offset_x + (stem_length / 2)

stem = (
    cq.Workplane("XY")
    .workplane(offset=bulb_height) # Move to top of bulb
    .center(stem_center_x, 0)
    .rect(stem_length, stem_width)
    .extrude(stem_height)
)

# Step 6: Fuse the stem and bulb
thermometer = bulb.union(stem)

# Step 7: Rotate the assembly if desired. For example, rotate so the stem is horizontal (along X)
# Here, we keep it in the XY plane; rotate if needed (example: rotate 90 deg about Y to stand up)
# Uncomment for vertical orientation:
# thermometer = thermometer.rotate((0,0,0), (0,1,0), 90)

# Export to STL
thermometer.val().exportStl("Const.stl")