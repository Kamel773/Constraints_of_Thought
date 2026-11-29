from cadquery import cq

cq.Workplane("XY").circle(1.5 / 2).circle((1.5 -0.203459* 2) / 2).extrude(0.00656).translate((0, 0, 6.56 / 2)).val().exportStl("CoT.stl")