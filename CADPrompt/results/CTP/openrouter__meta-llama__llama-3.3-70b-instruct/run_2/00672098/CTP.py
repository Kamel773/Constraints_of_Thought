import cadquery as cq

drawing = (cq.Workplane('XY')
              .rect(0.337772, 0.75)
              .extrude(0.021792))
result = (drawing.faces('>Z')
              .rect(0.301352, 0.71368)
              .cutThruAll())
result = result.faces('<Z').fillet(0.01)
result.val().exportStl('CTP.stl')