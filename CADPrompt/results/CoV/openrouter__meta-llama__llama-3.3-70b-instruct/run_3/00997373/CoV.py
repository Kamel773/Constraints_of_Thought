import cadquery as cq

# Create a workplane and draw a rectangle
result = cq.Workplane("XY").rect(1.5, 0.016304)

# Extrude the result before adding holes
result = result.extrude(1.22283)

# Add holes to the rectangle
result = result.faces(">Z").workplane().center(0.433378, 0).hole(0.130435/2)
result = result.faces(">Z").workplane().center(0.433378 +0.195652, 0).hole(0.130435/2)
result = result.faces(">Z").workplane().center(0.433378 +0.195652*2, 0).hole(0.130435/2)

# Export the result as an STL file
result.val().exportStl("CoV.stl")