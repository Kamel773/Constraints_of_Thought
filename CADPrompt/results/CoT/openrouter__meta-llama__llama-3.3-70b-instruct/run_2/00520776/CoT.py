from cadquery import cq

cylinder = (cq.Workplane("XY").circle(0.75).extrude(0.381001) - 
              cq.Workplane("XY").circle(0.030099).extrude(0.381001))

cylinder.val().exportStl("CoT.stl")