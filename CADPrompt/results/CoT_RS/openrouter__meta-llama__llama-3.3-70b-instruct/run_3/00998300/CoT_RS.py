from cadquery import cq

cq.Workplane("XY").rect(0.036, 0.0135).extrude(0.9).union(cq.Workplane('XY').rect(0.24, 0.0135).extrude(0.036).translate((0, 0, 0.9 - 0.15))).val().exportStl("CoT_RS.stl")