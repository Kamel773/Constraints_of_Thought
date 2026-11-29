import cadquery as cq

# Rectangle dimensions
length = 0.9   # along X
width = 1.5    # along Y
height = 0.75  # extrusion height

# Hole parameters
hole_diameter = 0.45
hole_radius = hole_diameter / 2
hole_offset = 0.075  # offset left of center along X

# Build the solid block
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate center position for the hole on the top face
# Center of rectangle is (0, 0). Left is negative X, so subtract offset.
hole_center_x = -hole_offset
hole_center_y = 0

# Cut the hole from the top face
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("MCTS.stl")