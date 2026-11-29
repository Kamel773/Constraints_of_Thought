import cadquery as cq
result = cq.Workplane('XY').rect(1.5, 0.017559).extrude(0.546823).faces('>Z').hole(0.301003, 0.446488, 0.050167).faces('>Z').hole(0.301003, 0.446488 + 0.301003 + 0.050167, 0.050167).faces('>Z').hole(0.301003, 0.446488 + 2 * (0.301003 + 0.050167), 0.050167)
result = result.rotate(cq.Vector(0,0,1), 180)
result.val().exportStl('CTP.stl')