from cadquery import cq

cq.Workplane("XY").circle(0.75).extrude(0.6).faces(">Z").shell(-0.075).val().exportStl("ToT.stl")