from cadquery import cq

# Define the dimensions
length = 1.5
width = 0.40625
height = 0.023438
diameter = 0.046875
radius = diameter / 2
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create the rectangular base plate
rect = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the small cylindrical holes
hole1 = cq.Workplane('XY').circle(radius).extrude(height)
hole2 = cq.Workplane('XY').circle(radius).extrude(height)
hole3 = cq.Workplane('XY').circle(radius).extrude(height)

# Position the holes
hole1 = hole1.translate((left_padding, width / 2, 0))
hole2 = hole2.translate((length - right_padding - diameter / 2, width / 2, 0))
hole3 = hole3.translate((length - right_padding - diameter / 2, width - width_padding - diameter / 2, 0))

# Apply side padding to the holes
if hole1.val().BoundingBox().xmin < side_padding:
    hole1 = hole1.translate((side_padding - hole1.val().BoundingBox().xmin, 0, 0))
if hole2.val().BoundingBox().xmax + diameter / 2 > length - side_padding:
    hole2 = hole2.translate((length - side_padding - diameter / 2 - hole2.val().BoundingBox().xmax, 0, 0))
if hole3.val().BoundingBox().xmax + diameter / 2 > length - side_padding:
    hole3 = hole3.translate((length - side_padding - diameter / 2 - hole3.val().BoundingBox().xmax, 0, 0))

# Cut the holes from the rectangular base plate
result = rect.cut(hole1).cut(hole2).cut(hole3)

# Translate the entire part to align the base with the origin in the Z-axis
result = result.translate((0, 0, -height / 2))

# Export the result as an STL file
result.val().exportStl('Const.stl')