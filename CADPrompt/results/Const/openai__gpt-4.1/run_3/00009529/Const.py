import cadquery as cq

# Parameters from description and constraints
length = 1.5
width = 0.55102
height = 0.08347

side_right = 0.438776
height_right = 0.280162

side_left = 0.331633
height_left = 0.127551

# Derived values for positioning
# Rectangle center at (0, 0)
rect_min_x = -length/2
rect_max_x = length/2
rect_center_y = 0

# Right square: align its min_x with rect_max_x, center vertically
right_sq_center_x = rect_max_x + side_right/2
right_sq_center_y = rect_center_y

# Left square: align its max_x with rect_min_x, center vertically
left_sq_center_x = rect_min_x - side_left/2
left_sq_center_y = rect_center_y

# Build main rectangle
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Build right square (on rectangle's right edge)
right_square = (
    cq.Workplane("XY")
    .center(right_sq_center_x, right_sq_center_y)
    .rect(side_right, side_right)
    .extrude(height_right)
)

# Build left square (on rectangle's left edge)
left_square = (
    cq.Workplane("XY")
    .center(left_sq_center_x, left_sq_center_y)
    .rect(side_left, side_left)
    .extrude(height_left)
)

# Fuse all parts
result = base.union(right_square).union(left_square)

# Export to STL
result.val().exportStl("Const.stl")