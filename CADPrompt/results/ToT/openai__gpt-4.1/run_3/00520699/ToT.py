import cadquery as cq

# Parameters
diam = 0.15
cyl_height = 0.0375
rect_len = 0.691425
rect_wid = 0.093715
rect_height = 0.02625  # rectangle height is less than cylinder

# Create main circle (bulb of thermometer)
thermo = cq.Workplane('XY').circle(diam/2).extrude(cyl_height)

# Positioning rectangle
# The rectangle should sit tangent to the top edge of the circle,
# so its center is offset (diam/2 + rect_len/2) in X (or Y) from the circle center.
# We'll build the rectangle so it sits on top of the cylinder, shifted in X direction.
# We'll make sure the rectangle's bottom is flush with the top of the circle (z = cyl_height)
rect_offset_x = (diam/2) + (rect_len/2)
rect_z = cyl_height  # base of rectangle at the top of cylinder

thermo = (
    thermo
    .faces('>Z').workplane()
    .transformed(offset=(rect_offset_x, 0, 0))
    .rect(rect_len, rect_wid, centered=True)
    .extrude(rect_height)
)

# Optional: rotate so the long axis is vertical (if desired; here, -90deg about Y)
thermo = thermo.rotate((0,0,0), (0,1,0), -90)

# Export
thermo.val().exportStl('ToT.stl')