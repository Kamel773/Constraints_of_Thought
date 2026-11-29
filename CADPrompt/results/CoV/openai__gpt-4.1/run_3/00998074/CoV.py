import cadquery as cq

# Parameters
circle_d = 0.358436
circle_r = circle_d / 2
rect_len = 0.592709
rect_w = 0.192347  # not used
rect_h = rect_w * 7
overlap = 0.02193
hole_d = 0.052367
hole_offset = 0.048552
extrude_depth = 0.029536

# Geometry calculations
# Place bulb at origin; rectangle above, overlapping by 'overlap' units
# rectangle bottom y = circle_r - overlap
rect_center_y = circle_r - overlap + rect_h/2

# Start workplane
wp = cq.Workplane('XY')

# Draw the circle at origin
sketch = wp.circle(circle_r)

# Move to rectangle center, draw rectangle (centered on x, not y)
sketch = sketch.moveTo(0, rect_center_y).rect(rect_len, rect_h, centered=(True, False))

# Now we have two shapes on the same sketch; extrude both together
solid = sketch.extrude(extrude_depth)

# Cut hole: hole center y = rect_center_y + rect_h/2 - hole_offset - hole_d/2
hole_center_y = rect_center_y + rect_h/2 - hole_offset - hole_d/2
solid = solid.faces('>Z').workplane().center(0, hole_center_y - extrude_depth/2).hole(hole_d)

# Export STL
solid.val().exportStl('CoV.stl')