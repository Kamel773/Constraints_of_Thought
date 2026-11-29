from cadquery import cq

cq.Workplane("XY").rect(10, 10).extrude(5).val().exportStl("CoT_RS.stl")