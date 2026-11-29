import cadquery as cq

# Rectangle dimensions
length = 0.9
width = 1.5
height = 0.75

# Hole parameters
diameter = 0.45
offset = 0.075  # Offset from center towards the left (negative X)

# Create base box
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate the center position for the hole
hole_x = -offset  # X offset towards the left (negative direction)
hole_y = 0        # Centered in Y

# Add the hole
result = (
    result.faces(">Z")
    .workplane(centerOption='CenterOfBoundBox')
    .center(hole_x, hole_y)
    .hole(diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")