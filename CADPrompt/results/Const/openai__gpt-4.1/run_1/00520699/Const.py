import cadquery as cq

# Step 1: Sketch the bulb base as a circle (diameter 0.15)
bulb_diameter = 0.15
bulb_height = 0.0375
stem_length = 0.691425
stem_width = 0.093715
stem_height = 0.02625

# Step 2: Extrude the circle to form the bulb (cylinder)
bulb = cq.Workplane("XY").circle(bulb_diameter / 2).extrude(bulb_height)

# Step 3: Sketch the rectangle (stem) on the top face of the bulb
# The rectangle's short edge (width) is flush with the top edge of the cylinder and both are centered laterally.
# The stem should not overlap the bulb, only touch it.
# Place the stem so that its width is centered on the bulb, and its rear edge is flush with the bulb's top edge.

# Calculate the offset needed to center the stem widthwise and align its short edge with the bulb
offset_x = 0  # centered in X
offset_y = 0  # centered in Y
# The stem will be shifted along Y so its rear short edge is flush with the bulb's outer edge. Since the bulb is centered at (0,0),
# the top face of the bulb runs from -bulb_diameter/2 to +bulb_diameter/2 in X and Y.
# Place the rectangle so its back (Y-min) edge is at +bulb_diameter/2 (i.e., the top of the bulb)
stem_offset_y = bulb_diameter / 2 + stem_length / 2  # Shift so rear edge touches bulb's top

# Step 4: Make the stem on the correct plane and location
stem = (
    cq.Workplane("XY")
    .workplane(offset=bulb_height - stem_height)  # Place it so top of stem aligns with bulb
    .center(offset_x, stem_offset_y)
    .rect(stem_width, stem_length)
    .extrude(stem_height)
)

# Step 5: Union the bulb and stem
thermometer = bulb.union(stem)

# Step 6: Rotate the assembly 90 deg around Y axis for proper orientation
thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)

# Export as STL
thermometer.val().exportStl("Const.stl")