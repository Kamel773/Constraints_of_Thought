from cadquery import cq

cq.Workplane("XY").rect(0.20312, 0.20312).extrude(0.75).rotate(cq.Vector(0, 0, 1), (0, 0, 0), -90).val().exportStl("CoT.stl")