from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").cylinder(0.014425, 1.5).val().exportStl("CoT_RS.stl")