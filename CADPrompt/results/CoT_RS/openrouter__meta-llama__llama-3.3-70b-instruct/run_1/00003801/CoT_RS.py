from cadquery import cq

cylinder = (cq.Workplane('XY').circle(0.75).extrude(0.09494))
hole = (cq.Workplane('XY').circle(0.46519).extrude(0.09494))
result = cylinder.cut(hole)
result.val().exportStl('CoT_RS.stl')