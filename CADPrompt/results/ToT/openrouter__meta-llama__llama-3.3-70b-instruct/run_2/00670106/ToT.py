from cadquery import cq

cq.Workplane("XY").circle(0.75).extrude(0.440903).val().exportStl("ToT.stl")