import cadquery as cq

# Dimensions
length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625

# Create base rectangle
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole center position (top right corner, padding from both edges)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding

# Add the hole
part = (
    part.faces(">Z")
    .workplane()
    .pushPoints([(hole_x, hole_y)])
    .hole(hole_dia)
)

# Export as STL
part.val().exportStl("ToT.stl")