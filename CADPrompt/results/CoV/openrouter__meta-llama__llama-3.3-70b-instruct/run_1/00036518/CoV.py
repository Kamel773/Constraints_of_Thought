import cadquery as cq

cylinder = cq.Workplane('XY').cylinder(0.375/2, 0.691189)
rect = cq.Workplane('XY').rect(0.208765, 0.375).center(0, 0).extrude(0.691189)
result = cylinder.cut(rect)
result = result.rotate((0,0,0), (0,0,1), 45)
result.val().exportStl('CoV.stl')