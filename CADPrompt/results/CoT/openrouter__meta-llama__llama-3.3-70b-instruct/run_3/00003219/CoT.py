from cadquery import cq

cylinder = (cq.Workplane("XY").cylinder(0.27226, 1.23718)).val().exportStl("CoT.stl")