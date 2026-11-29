import cadquery as cq

cq.Workplane("XY").rect(0.042, 0.0018).extrude(0.021)
result = (cq.Workplane('XY').rect(0.042, 0.0018).extrude(0.021)
           .union(cq.Workplane('XY').rect(0.021, 0.021).translate((0.021/2, 0.0018)).extrude(0.021))
           .union(cq.Workplane('XY').rect(0.0192, 0.0192).translate((0.021/2, 0.0018 + 0.021)).extrude(0.84)))
result.val().exportStl('CTP.stl')