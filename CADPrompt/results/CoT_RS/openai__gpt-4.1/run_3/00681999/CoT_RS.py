import cadquery as cq

# Parameters
rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25
cutout_size = 0.25

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
)

# Calculate the center position for the square cutout
# The center of the cutout should be horizontally centered,
# and its top edge should align with the rectangle's top edge.
# Since the rectangle is extruded from z=0 to z=0.25, perform the cutout on the front face.

# The Y coordinate for the center of the cutout
# Rectangle's top edge is at y = +rect_height/2
# So, cutout center y = top edge - (cutout_size/2)
cutout_center_y = (rect_height / 2) - (cutout_size / 2)

# The X coordinate for the center is 0 (centered)
cutout_center_x = 0

# Cut the square from the front face
result = (
    result.faces(">Y")
    .workplane(centerOption="CenterOfBoundBox")
    .center(cutout_center_x, cutout_center_y - rect_height/2)  # shift relative to face origin
    .rect(cutout_size, cutout_size)
    .cutBlind(-extrude_depth)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
