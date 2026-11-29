from cadquery import cq

cylinder = cq.Workplane('XY').cylinder(0.014425, 1.5)
# Save the result as an STL file
cylinder.val().exportStl("CoT.stl")