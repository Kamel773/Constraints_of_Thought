import cadquery as cq

# Parameters
total_length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
edge_padding = 0.048699

# Create the base rectangle and extrude
rect = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Determine the Y and Z coordinates for the hole centers
# Holes go through the height, so they are centered in Y and Z.
hole_center_y = 0  # Centered along the width
hole_center_z = height / 2  # Centered in height

# X positions of the two holes (from each end, accounting for padding)
hole1_x = -(total_length / 2 - edge_padding)
hole2_x = (total_length / 2 - edge_padding)

# Add the two holes
result = (
    rect
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(hole1_x, hole_center_y), (hole2_x, hole_center_y)])
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")