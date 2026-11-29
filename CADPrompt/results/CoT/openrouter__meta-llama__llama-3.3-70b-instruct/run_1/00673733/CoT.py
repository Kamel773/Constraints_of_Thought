from cadquery import cq

crescent_shape = (cq.Workplane('XY').cylinder(0.249945 / 2, 0.75).translate((0, 0, 0)) - 
                  cq.Workplane('XY').cylinder(0.249945 / 2, 0.75).translate((0, 0, 0.125404))).translate((0, -0.75 / 2, 0))
crescent_shape.val().exportStl("CoT.stl")