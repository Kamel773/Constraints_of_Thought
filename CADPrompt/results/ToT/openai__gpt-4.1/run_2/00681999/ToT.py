import cadquery as cq

# Rectangle dimensions
rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25

# Square cutout dimensions
cutout_size = 0.25

# Calculate cutout position:
# The cutout should be centered horizontally on the rectangle,
# its top edge aligned to the top edge of the rectangle,
# and it extends downward to about the center of the rectangle.
# So the bottom of the cutout is at y = rect_height/2 (center of the rectangle)
# The top edge of the rectangle is at y = rect_height/2
# So the cutout's top edge is at y = rect_height/2, and bottom edge at y = rect_height/2 - cutout_size.

# Start from the origin at the center of the rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Cutout center position:
# x = 0 (centered horizontally)
# y = rect_height/2 - cutout_size/2
cutout_center_y = rect_height/2 - cutout_size/2

result = (
    result.faces("<Z")
    .workplane()
    .center(0, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-extrude_depth)
)

result.val().exportStl("ToT.stl")