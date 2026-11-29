import cadquery as cq

# Main rectangle parameters
base_length = 1.05
base_width = 0.375
base_height = 0.9

# Groove rectangle parameters
side_length = 0.6
side_width = 0.15
side_height = 0.9

# Start with the main base in the XY plane at origin
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# For left groove: find the left (-X) face (selector should be '<X' not '<-X')
left_face = base.faces("<X").workplane(centerOption="CenterOfBoundBox")
# The sketch should be centered vertically (Y, Z), flush with the face in X
# Place the rectangle so that its center is at (0, 0) on the left face
left_groove = (
    left_face
    .center(0, 0)  # center in Y, Z (face's local coordinates)
    .rect(side_length, side_width)
    .extrude(-side_height)  # extrude outward from the left face, -X direction
)

# For right groove: find the right (+X) face (selector should be '>X' not '<+X')
right_face = base.faces(">X").workplane(centerOption="CenterOfBoundBox")
right_groove = (
    right_face
    .center(0, 0)
    .rect(side_length, side_width)
    .extrude(side_height)  # extrude outward from the right face, +X direction
)

# Combine all parts
result = base.union(left_groove).union(right_groove)

# Export the result as STL
result.val().exportStl("Const.stl")