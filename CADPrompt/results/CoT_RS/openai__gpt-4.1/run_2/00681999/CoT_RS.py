import cadquery as cq

# Parameters
rect_width = 0.75
rect_height = 0.5
cutout_size = 0.25
extrude_depth = 0.25

# Calculate cutout position
# The cutout is to be centered horizontally, and its top edge aligns with the top edge of the rectangle.
# So its center is at (0, rect_height/2 - cutout_size/2)

cutout_center_y = (rect_height / 2) - (cutout_size / 2)

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Create the square cutout as a negative shape and cut it
result = (
    result.faces("<Z")
    .workplane()
    .center(0, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-extrude_depth)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
