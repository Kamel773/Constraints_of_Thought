from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.014425).extrude(1.5)).val().exportStl("CoT.stl")