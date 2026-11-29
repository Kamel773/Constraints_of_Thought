import cadquery as cq

# Step 1: Create a rectangle centered at the origin in the XY plane
length = 0.66788
width = 0.75
extrude_height = 0.32847

result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(extrude_height)
)

# Step 2: Export the result as an STL file
result.val().exportStl("CoT.stl")