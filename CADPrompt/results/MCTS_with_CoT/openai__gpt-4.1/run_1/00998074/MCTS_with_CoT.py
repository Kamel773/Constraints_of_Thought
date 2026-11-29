import cadquery as cq

# Parameters
circle_d = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = 7 * rect_width
circle_overlap = 0.02193
hole_d = 0.052367
hole_offset_top = 0.048552
extrude_depth = 0.029536

# Create base workplane
wp = cq.Workplane("XY")

# Draw the large bulb circle centered at origin
bulb = wp.circle(circle_d/2)

# Position the rectangle (stem)
bulb_radius = circle_d/2
# Rectangle is attached to the right side of the circle. Its bottom edge overlaps the circle by 'circle_overlap'
# So, the rectangle's bottom edge is (bulb_radius - circle_overlap) above the center
rect_y = bulb_radius - circle_overlap
rect_x = 0  # horizontally aligned with origin

# Draw rectangle with its bottom edge at y = rect_y
# The rectangle is thin and long; its width is along X, length along Y
stem = bulb.moveTo(0, rect_y).rect(rect_width, rect_length, centered=(True, False))

# Add the small hole near the top edge of the rectangle
# The rectangle's top edge is at y = rect_y + rect_length
hole_center_y = rect_y + rect_length - hole_offset_top
hole_center_x = 0  # centered in X
stem_with_hole = stem.moveTo(hole_center_x, hole_center_y).circle(hole_d/2)

# Cut the hole
final_sketch = stem_with_hole

# Make a closed profile (the hole will be cut due to the sketch)
solid = final_sketch.extrude(extrude_depth)

# Cut the hole by extruded cut (since the hole is a closed circle in the sketch, extrusion will cut it)

solid.val().exportStl("MCTS_with_CoT.stl")