from cadquery import cq

cq.Workplane("XY").circle(0.340909).extrude(0.681818).faces("<Z").workplane().circle(0.75).extrude(0.252273).val().exportStl("CoT_RS.stl")