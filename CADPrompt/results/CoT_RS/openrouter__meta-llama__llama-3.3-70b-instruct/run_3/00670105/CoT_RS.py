from cadquery import cq

cq.Workplane("XY").polyline([(0, 0), (0.477273, 0), (0.477273, 0.2727275), (0.2727275, 0.2727275), (0.204545/2, 0.2727275 + (0.477273 - 0.204545)/2)]).close().extrude(0.75).val().exportStl("CoT_RS.stl")