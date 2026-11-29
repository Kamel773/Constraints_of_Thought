from cadquery import cq

cq.Workplane("XY").rect(1.49593/2, 0.382114).translate((0.026423,0)).wedge(0.910569/2, 90, 0.589754, -0.745569, 0, 0.745569, 0).val().exportStl("CoT_RS.stl")