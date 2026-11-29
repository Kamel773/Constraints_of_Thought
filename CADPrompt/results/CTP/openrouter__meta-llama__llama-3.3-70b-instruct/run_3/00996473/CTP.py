import cadquery as cq
result = cq.Workplane().rect(1.5, 0.40625).extrude(0.023438).faces('>Z').hole(0.046875/2, 0.023438).translate((0.242188 + 0.046875/2 - 0.75, 0.40625/2 - 0.203125, 0)).hole(0.046875/2, 0.023438).translate((1.5 - 0.242228 - 0.046875/2 - 0.75, 0.40625/2 - 0.039062 - 0.203125, 0)).hole(0.046875/2, 0.023438).translate((1.5 - 0.242228 - 0.046875/2 - 0.75, 0.40625/2 + 0.039062 - 0.203125, 0))
result = result.translate((0, 0, 0.023438/2))
result.val().exportStl('CTP.stl')