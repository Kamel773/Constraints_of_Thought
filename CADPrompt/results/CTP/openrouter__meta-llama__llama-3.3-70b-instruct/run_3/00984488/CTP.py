import cadquery as cq

# Create a workplane and draw a rectangle
result = cq.Workplane().rect(0.86802, 0.86802)

# Extrude the rectangle to create a 3D shape
result = result.extrude(0.152284)

# Select the top face and apply a fillet with a smaller radius to avoid the BRep_API error
result = result.faces('>Z').fillet(0.01)

# Export the result as an STL file
result.val().exportStl('CTP.stl')