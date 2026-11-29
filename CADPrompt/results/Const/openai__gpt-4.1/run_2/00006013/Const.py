import cadquery as cq

# Step 1: Define rectangle dimensions
length = 0.42
width = 0.75

# Step 2: Define extrusion thickness
depth = 0.015

# Create a workplane, draw the rectangle, and extrude
result = (
    cq.Workplane("XY")
    .rect(width, length)  # width first, then height (CadQuery convention)
    .extrude(depth)
)

# Export the result as STL
result.val().exportStl("Const.stl")