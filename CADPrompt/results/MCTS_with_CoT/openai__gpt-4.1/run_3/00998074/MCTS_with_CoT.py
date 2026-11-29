import cadquery as cq

# Parameters
circle_dia = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7  # 4.148963
circle_overlap = 0.02193
hole_dia = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

# Calculate rectangle position
circle_radius = circle_dia / 2
rect_bottom_to_circle_center = circle_radius - circle_overlap
rect_bottom_y = rect_bottom_to_circle_center
rect_center_y = rect_bottom_y + rect_height / 2

# The rectangle is placed vertically above the circle, centered left/right at x=0
# Start sketch on XY plane
wp = cq.Workplane("XY")

# Draw main circle
wp = wp.circle(circle_radius)

# Draw rectangle (centered on x=0, bottom at y=rect_bottom_y)
rect_center = (0, rect_center_y)
wp = wp.rect(rect_length, rect_height).translate(rect_center)

# Draw the hole near the top edge of the rectangle
# The rectangle's top edge is at y = rect_bottom_y + rect_height
hole_center_y = rect_bottom_y + rect_height - hole_offset_from_top
hole_center = (0, hole_center_y)
wp = wp.circle(hole_dia / 2).translate(hole_center)

# Use the region to form a closed sketch: circle + rectangle minus hole
profile = wp.combine()  # combines the wires into a single face
solid = profile.extrude(extrude_depth)

# Cut the hole
solid = solid.faces("<Z").workplane().center(0, hole_center_y).hole(hole_dia)

solid.val().exportStl("MCTS_with_CoT.stl")