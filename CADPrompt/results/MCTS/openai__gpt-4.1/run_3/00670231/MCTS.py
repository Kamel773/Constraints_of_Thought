import cadquery as cq

# Parameters
dx = 0.9    # length (X direction)
dy = 1.5    # width (Y direction)
dz = 0.75   # height (Z direction)
hole_dia = 0.45
hole_offset = 0.075  # offset along X (length) direction, left from center

# Step 1: Sketch rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(dx, dy)
    .extrude(dz)
)

# Step 2: Make the hole on the top face
# The center of the rectangle is at (0,0) in XY. To move left, move negative X by hole_offset.
hole_center = (-hole_offset, 0)

result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(*hole_center)
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("MCTS.stl")