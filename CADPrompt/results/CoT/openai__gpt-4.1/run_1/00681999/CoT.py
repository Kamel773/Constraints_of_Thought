import cadquery as cq

# Rectangle parameters
rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25

# Square cutout parameters
cutout_size = 0.25

# Calculate position of the square cutout
# The center X is at the middle of rectangle
cutout_center_x = 0
# Top edge of rectangle is at y = rect_height/2
# Square cutout top edge aligns with this, so its center is at:
cutout_center_y = (rect_height/2) - (cutout_size/2)

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Make the square cutout
result = (
    result.faces("<Z")  # select the bottom face, as extrude goes up
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(extrude_depth)
)

# Export to STL
result.val().exportStl("CoT.stl")