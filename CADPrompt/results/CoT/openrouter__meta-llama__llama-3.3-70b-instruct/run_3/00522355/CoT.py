from cadquery import cq

cylinder = (cq.Workplane('XY').circle(0.266827).extrude(0.75)).faces('>Z').fillet(0.008654)
cylinder = cylinder.faces('<Z').circle(0.045072).extrude(-0.034616)
cylinder = cylinder.faces('<Z').circle(0.266827).extrude(-0.017308)
result = cylinder.val().exportStl('CoT.stl')