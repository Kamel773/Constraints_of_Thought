from cadquery import cq

cq.Workplane("XY").rect(0.75, 0.0075).extrude(0.075).val().exportStl("ToT.stl")