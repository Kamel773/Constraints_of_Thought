import cadquery as cq

# Create a workplane and draw a cylinder
result = cq.Workplane('XY').cylinder(0.3, 1.5)

# Create a cutout
ctout = result.faces('>Z').workplane().rect(0.235, 0.6).extrude(-0.292)

# Cut the cutout from the result
result = result.cut(ctout)

# Export the result as an STL file
result.val().exportStl("CoV.stl")