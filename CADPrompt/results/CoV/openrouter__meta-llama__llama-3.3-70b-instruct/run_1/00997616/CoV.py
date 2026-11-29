import cadquery as cq

result = cq.Workplane('XY').rect(1.30586, 0.616516)
result = result.faces('<Z').workplane().moveTo(0, 0).lineTo(1.30586/2, 1.25576 - 0.616516).lineTo(1.30586, 0).close().cutThruAll()
result = result.faces('>Z').workplane().moveTo(0, 0).lineTo(0.019678, 0.101205).lineTo(0, 0).close().cutThruAll()
result = result.faces('>Z').workplane().moveTo(1.30586, 0).lineTo(1.30586-0.019678, 0.101205).lineTo(1.30586, 0).close().cutThruAll()
result = result.extrude(0.023051)
result = result.rotate((0,0,1), -90).translate((0.605354, -0.75, 0))
result.val().exportStl('CoV.stl')