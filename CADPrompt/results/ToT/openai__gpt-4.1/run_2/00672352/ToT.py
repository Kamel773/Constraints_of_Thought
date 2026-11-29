import cadquery as cq

# Dimensions
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
padding = 0.015625

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate center position of the hole (top right corner, padded)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding

# Add the circular hole
result = (
    result.faces(">Z")
    .workplane()
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")