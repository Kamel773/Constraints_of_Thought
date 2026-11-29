from cadquery import cq

cq.Workplane("XY").circle(0.75 - 0.0065165).circle(0.75).extrude(0.26068).translate((0, 0, 0)).val().exportStl("CoT.stl")