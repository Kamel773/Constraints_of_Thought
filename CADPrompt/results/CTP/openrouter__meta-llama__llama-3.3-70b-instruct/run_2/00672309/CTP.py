import cadquery as cq
result = cq.Workplane().cylinder(0.6, 0.749023).faces('>Z').hole(0.374063).workplane(offset=0.6).rect(0.749023 / 2, 0.188827).extrude(-0.6).translate((0.749023 / 2 + 0.142454, 0, 0))
result.val().exportStl('CTP.stl')