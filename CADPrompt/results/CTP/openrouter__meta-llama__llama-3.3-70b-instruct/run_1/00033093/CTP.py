import cadquery as cq
result = cq.Workplane().rect(1.16102, 0.0729).extrude(1.5).faces('+Z').hole(0.072899/2, (0.252909-0.03645), (0.0729/2-0.03645)).hole(0.072899/2, (1.16102-0.127776-0.03645), (0.0729/2-0.03645))
result.val().exportStl('CTP.stl')