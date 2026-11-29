import cadquery as cq

# Step 1: Sketch base circle (bulb)
bulb_diameter = 0.15
bulb_radius = bulb_diameter / 2
bulb_height = 0.0375

bulb = (
    cq.Workplane("XY")
    .circle(bulb_radius)
    .extrude(bulb_height)
)

# Step 3: Sketch rectangle (stem) at the top edge of the bulb
stem_length = 0.691425   # along Y
stem_width = 0.093715    # along X
stem_height = 0.02625    # along Z

# The rectangle's center Y position:
# rectangle_center_y = (bulb_diameter / 2) + (stem_length / 2)
stem_center_x = 0
stem_center_y = (bulb_diameter / 2) + (stem_length / 2)
stem_base_z = 0

stem = (
    cq.Workplane("XY")
    .center(stem_center_x, stem_center_y)
    .rect(stem_width, stem_length)
    .extrude(stem_height)
)

# Step 5: Positioning is handled by the center() above -- bottom edge of rectangle at bulb's top edge

# Step 6: Union the bulb and stem
thermometer = bulb.union(stem)

# Step 7: Rotate the assembly so the stem lies along the X axis
# Rotate 90 degrees about Y axis at the origin
thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)

# Export the solid
thermometer.val().exportStl("Const.stl")