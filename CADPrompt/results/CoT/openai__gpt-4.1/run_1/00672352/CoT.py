import cadquery as cq

# Dimensions
length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625

# Create rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate center position for the hole
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding

# Add hole in the top right corner (from top view)
result = (
    result.faces(">Z")
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(hole_x, hole_y)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT.stl")