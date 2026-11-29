import cadquery as cq
result = (cq.Workplane('XY').rect(0.5, 0.5).extrude(0.633333).faces('>Z').circle(0.158333).extrude(0.116667).union(cq.Workplane('XY').rect(0.5, 0.5).extrude(0.633333)) - cq.Workplane('XY').rect(0.411666, 0.411666).extrude(0.533333).translate((0, 0, -0.05)))
result.val().exportStl('CTP.stl')