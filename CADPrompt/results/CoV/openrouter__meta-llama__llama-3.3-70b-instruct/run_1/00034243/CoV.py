import cadquery as cq
result = cq.Workplane('XY').circle(0.75).extrude(0.1)
offset = 0.75 - 562 - 0.041187
result = result.faces('>Z').workplane().center(offset, offset).hole(0.0562, 0.1)
result = result.faces('>Z').workplane().center(-offset, offset).hole(0.0562, 0.1)
result = result.faces('>Z').workplane().center(offset, -offset).hole(0.0562, 0.1)
result = result.faces('>Z').workplane().center(-offset, -offset).hole(0.0562, 0.1)
result = result.rotate((0,0,1), (0,0,0), 45).rotate((0,1,0), (0,0,0), 90)
result.val().exportStl('CoV.stl')