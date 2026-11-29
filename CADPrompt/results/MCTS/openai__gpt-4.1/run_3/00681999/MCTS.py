import cadquery as cq

# Dimensions
rect_width = 0.75
rect_height = 0.5
rect_depth = 0.25
square_size = 0.25

# Create the base rectangle and extrude it
base = cq.Workplane("XY").rect(rect_width, rect_height).extrude(rect_depth)

# Position the square cutout so its top edge is aligned with the top edge of the rectangle, centered horizontally
cutout_center_x = 0
cutout_center_y = (rect_height / 2) - (square_size / 2)

# Create the cutout
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .rect(square_size, square_size)
    .extrude(rect_depth + 1e-3)
)

# Cut the square from the base
final = base.cut(cutout)

# Export to STL
final.val().exportStl("MCTS.stl")