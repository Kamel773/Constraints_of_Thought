import cadquery as cq
result = (cq.Workplane('XY').rect(18869, 0.870954).extrude(0.108869).fillet(0.217746)).cut(cq.Workplane('XY').circle(0.0979825).extrude(0.108869, combine=True).translate((0.228625, 0.435477, 0)))
result.val().exportStl('CTP.stl')