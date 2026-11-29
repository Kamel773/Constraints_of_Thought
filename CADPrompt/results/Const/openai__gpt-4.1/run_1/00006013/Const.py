import cadquery as cq

# Step 1: Define rectangle dimensions
length = 0.42
width = 0.75

# Step 2: Define extrusion height
extrude_height = 0.015

# Create the rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(width, length)
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("Const.stl")