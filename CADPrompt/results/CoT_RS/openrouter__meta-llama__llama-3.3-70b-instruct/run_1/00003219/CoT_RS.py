from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.27226).extrude(1.23718))
result = cylinder.val().exportStl("CoT_RS.stl")