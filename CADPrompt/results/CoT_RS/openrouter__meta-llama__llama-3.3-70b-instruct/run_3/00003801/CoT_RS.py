from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.75).extrude(0.09494)
hole = cq.Workplane("XY").circle(0.46519).extrude(0.09494)
cylinder_with_hole = cylinder.cut(hole)
cylinder_with_hole.val().exportStl("CoT_RS.stl")