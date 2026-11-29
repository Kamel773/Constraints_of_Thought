import cadquery as cq

# Parameters
dx = 1.5       # Length (X direction)
dy = 1.2       # Width (Y direction)
dz = 0.15      # Height (Z direction)
d_center = 0.675    # Diameter of central hole
d_small = 0.1968    # Diameter of small holes
edge_offset = 0.033 # Offset of small holes from left/right edges

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Cut large central hole
result = (
    result.faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .hole(d_center)
)

# Compute X positions of small holes (left and right)
x_left = -dx/2 + edge_offset + d_small/2
x_right = dx/2 - edge_offset - d_small/2
y_center = 0

# Drill two small holes
result = (
    result.faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(x_left, y_center), (x_right, y_center)])
    .hole(d_small)
)

# Export as STL
result.val().exportStl("MCTS.stl")