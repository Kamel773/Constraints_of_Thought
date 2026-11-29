import cadquery as cq

cq.Workplane = cq.Workplane
result = cq.Workplane("XY").box(1.5, 0.017559, 0.546823).faces("+Z").hole(cq.Workplane("XY").circle(0.301003/2).extrude(-0.546823), (0, 0, 0)).hole(cq.Workplane("XY").circle(0.301003/2).extrude(-0.546823), (0.301003 + 0.050167, 0, 0)).hole(cq.Workplane("XY").circle(0.301003/2).extrude(-0.546823), (2 * (0.301003 + 0.050167), 0, 0))
result = result.translate((0.446488, 0.050167, 0)).rotate((0,0,1), 180)
result.val().exportStl("CoV.stl")