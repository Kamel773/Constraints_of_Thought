from cadquery import cq

cq.Workplane("XY").cylinder(0.014425, 1.5).val().exportStl("ToT.stl")