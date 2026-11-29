import cadquery as cq
result = cq.Workplane('XY').circle(1.27949/2).extrude(1)
facing = result.faces('>Z')
rect = facing.rect(0.787604, 0.506095)
result = result.cutThruAll(rect)
result.val().exportStl('CTP.stl')