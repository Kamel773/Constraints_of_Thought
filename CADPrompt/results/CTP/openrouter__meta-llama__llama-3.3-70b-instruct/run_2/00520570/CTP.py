import cadquery as cq

# Create a workplane and draw a rectangle
result = cq.Workplane("XY").rect(0.767871, 12814).extrude(0.576632)

# Select the bottom face and create a new workplane
result = result.faces("<Z").workplane()

# Draw a new rectangle on the new workplane
result = result.rect(14978, 0.012814).extrude(0.576632)

# Loft between the top and bottom faces
result = result.loft()

# Export the result as an STL file
result.val().exportStl("CTP.stl")