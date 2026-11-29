from cadquery import cq

cq.Workplane("XY").rect(0.86802, 0.86802).center(0.43401, 0.43401).circle(0.43401).extrude(0.152284).val().exportStl("CoT.stl")