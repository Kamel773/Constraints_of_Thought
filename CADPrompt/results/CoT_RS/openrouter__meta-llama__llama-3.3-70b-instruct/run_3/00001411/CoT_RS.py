from cadquery import cq

cq = cq.CQ()
result = cq.cylinder(0.014425, 1.5).val().exportStl("CoT_RS.stl")