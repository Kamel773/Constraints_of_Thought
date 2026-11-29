import cadquery as cq

# Step 1: Define the main square profile as the base of the object
square_length = 1.1056
square_width = 1.22951

# Step 2/3: Define the small rectangles for both left and right edges
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width  # 0.737704

# Calculate square corners for placement reference
# The square is centered at (0,0)
sq_left = -square_length / 2
sq_right = square_length / 2
sq_top = square_width / 2
sq_bottom = -square_width / 2

# Left rectangle: Its left edge is coincident with the left of the square,
# centered vertically (y=0)
left_rect_center_x = sq_left + rect_length / 2
left_rect_center_y = 0

# Right rectangle: right edge coincident with right of square
right_rect_center_x = sq_right - rect_length / 2
right_rect_center_y = 0

# Start a new workplane at the origin, and build all 2D shapes in a single sketch
wp = (
    cq.Workplane("XY")
    .rect(square_length, square_width)
    .pushPoints([(left_rect_center_x, left_rect_center_y), (right_rect_center_x, right_rect_center_y)])
    .rect(rect_length, rect_height)
)

extrude_depth = 0.122951
solid = wp.extrude(extrude_depth)

solid.val().exportStl("Const.stl")