from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").cylinder(0.014425, 1.5)

# Save the output as an STL file
result.val().exportStl("ToT.stl")