import cadquery as cq

# Parameters
circle_diameter = 0.358436
rect_width = 0.592709   # along X
rect_length = 0.192347  # along Y (not used)
rect_height = 0.592709 * 7  # as specified, approx 7 times width
extrude_depth = 0.029536
circle_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_from_edge = 0.048552

# Derived values
circle_radius = circle_diameter / 2
# Rectangle's bottom Y = (circle_radius) - circle_overlap
rect_bottom_y = circle_radius - circle_overlap
rect_top_y = rect_bottom_y + rect_height

# Create the rectangle base at (0, rect_bottom_y)
main_profile = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .translate((0, rect_bottom_y + rect_height / 2, 0))  # center rectangle at correct Y
    .circle(circle_radius)
)
# This creates a wire with both rectangle and circle; now use .consolidateWires() and make a face:
main_profile = main_profile.consolidateWires().toPending().close().extrude(extrude_depth)
# But in cadquery, the best practice is combine as sketch, then extrude:
# So let's use a cleaner approach:
# Place rectangle at bottom, then add circle at (0, 0):
# The following will achieve that:
main_profile = (
    cq.Workplane("XY")
    .moveTo(0, rect_bottom_y + rect_height / 2)
    .rect(rect_width, rect_height, centered=True)
    .moveTo(0,0)
    .circle(circle_radius)
    .consolidateWires()
    .close()
)
thermometer = main_profile.extrude(extrude_depth)

# Add hole near top edge of the rectangle (hole on top face)
hole_center_x = 0
hole_center_y = rect_top_y - hole_offset_from_edge
# Get to top face, hole needs to be drilled from there
thermometer = (
    thermometer
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .center(hole_center_x, hole_center_y - (rect_bottom_y + rect_height/2))
    .hole(hole_diameter, extrude_depth)
)

# Export to STL
thermometer.val().exportStl("MCTS.stl")