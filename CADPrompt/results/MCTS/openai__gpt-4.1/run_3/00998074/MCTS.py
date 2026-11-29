import cadquery as cq

# Parameters
circle_diameter = 0.358436
rect_width = 0.592709   # Across thermometer (horizontal if thermometer is vertical)
rect_length = 0.192347  # Along thermometer (vertical if thermometer is vertical)
rect_height = rect_width * 7  # Height (extrusion direction is separate)
overlap = 0.02193
extrude_depth = 0.029536
hole_diameter = 0.052367
hole_edge_offset = 0.048552

# We'll build the sketch in the XY plane, with thermometer 'bulb' at origin
# We'll orient the thermometer vertically: circle at bottom, rectangle above

# Compute rectangle position:
bulb_radius = circle_diameter / 2
rect_bottom_y = bulb_radius - overlap  # Rectangle starts just above bottom, but overlaps bulb
rect_left_x = -rect_width / 2
rect_right_x = rect_width / 2
rect_top_y = rect_bottom_y + rect_length

# Start sketch
result = (
    cq.Workplane("XY")
    # Draw bulb
    .circle(bulb_radius)
    # Draw stem rectangle, overlapping with bulb
    .rect(rect_width, rect_length)
    .translate((0, rect_bottom_y + rect_length/2))
)

# Now, create a workplane for the rectangle area to cut the hole
# The rectangle's center is at (0, rect_bottom_y + rect_length/2)
hole_center_y = rect_bottom_y + rect_length - hole_edge_offset - hole_diameter/2
hole_center_x = 0  # centered

sketch = (
    cq.Workplane("XY")
    # Draw bulb
    .circle(bulb_radius)
    # Draw rectangle for stem
    .rect(rect_width, rect_length)
    .translate((0, rect_bottom_y + rect_length/2))
    # Cut hole near rectangle's top edge
    .moveTo(hole_center_x, hole_center_y)
    .circle(hole_diameter/2)
)

# Make a closed profile
thermometer = sketch.extrude(extrude_depth)

# Cut the hole (since it's in the sketch, it will be cut automatically)

# Export as STL
thermometer.val().exportStl("MCTS.stl")