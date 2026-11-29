from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").cylinder(0.375, 1.5).cut(cq.Workplane("XY").cylinder(0.15625, 1.5))

# Export the result to an STL file
result.val().exportStl("ToT.stl")