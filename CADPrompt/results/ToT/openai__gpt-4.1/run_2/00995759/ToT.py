import cadquery as cq

# Dimensions
length = 0.75     # X direction
width = 0.5       # Y direction
height = 0.375    # Z direction
semi_diam = 0.5357
semi_rad = semi_diam / 2

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Semi-circle sketch on one of the longer sides (length side)
# We'll place it on the +Y face (side at y = width/2)
# The semi-circle's flat edge is flush with the rectangle's side, so its center is at (0, width/2, height/2)
# and the arc extends away from the rectangle

# Cut the semi-circle
result = (
    result.faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # Center on face
    .moveTo(0, 0)  # Origin on face is at (0, height/2, ?)
    .moveTo(0, 0)  # just be explicit
    .center(0, 0)  # extra safe
    .moveTo(0, -semi_rad)  # Move to bottom of semi-circle
    .threePointArc((semi_rad, 0), (0, semi_rad))  # draw semi-circle upwards
    .close()
    .cutBlind(-height)  # Cut into the body
)

# Export as STL
result.val().exportStl("ToT.stl")