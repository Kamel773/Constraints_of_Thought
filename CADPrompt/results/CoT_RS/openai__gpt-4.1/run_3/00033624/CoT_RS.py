import cadquery as cq

# Dimensions
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_padding = 0.048699

# Create the long rectangle (box)
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate positions for the holes (along the length, centered along width)
hole_y = 0  # centered along width
offset_from_center = (length / 2) - edge_padding
hole1_x = -offset_from_center
hole2_x = offset_from_center

# Add the two holes
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(hole1_x, hole_y), (hole2_x, hole_y)])
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")