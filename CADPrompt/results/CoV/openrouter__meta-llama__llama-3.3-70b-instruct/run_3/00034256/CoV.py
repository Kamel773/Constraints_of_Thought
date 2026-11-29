import cadquery as cq

# Create a new workplane
result = cq.Workplane("XY").rect(0.75, 0.3)

# Extrude the rectangle to create a 3D object
result = result.extrude(0.15)

# Select the bottom face, create a workplane, and extrude a rectangle
result = result.faces("<Z").workplane().rect(0.75, 0.3).extrude(0.15)

# Select the top face, create a workplane, and extrude a larger rectangle
result = result.faces(">Z").workplane().rect(0.75, 0.75).extrude(0.3)

# Select the new top face, create a workplane, and extrude another rectangle
result = result.faces(">Z").workplane().rect(0.75, 0.3).extrude(0.15)

# Export the result as an STL file
result.val().exportStl("CoV.stl")