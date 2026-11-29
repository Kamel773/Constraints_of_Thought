from cadquery import cq

tot = cq.Workplane("XY").rect(0.42, 0.75).extrude(0.015)
tot.val().exportStl("ToT.stl")