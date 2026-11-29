from cadquery import cq

cq.Workplane("XY").circle(0.251911, forConstruction=True).circle(0.213158).extrude(-0.710526).union(
    cq.Workplane("XY").circle(0.251911).extrude(0.75)
).union(
    cq.Workplane("XY").workplane(offset=0.75-0.049342).circle(0.029605).extrude(0.631579)
).val().exportStl("CoT_RS.stl")