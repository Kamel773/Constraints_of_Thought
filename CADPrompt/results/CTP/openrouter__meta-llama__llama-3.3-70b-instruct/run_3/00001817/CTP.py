import cadquery as cq

cq.Workplane().rect(1.20302, 0.55872).extrude(0.020134).faces('<Z').fillet(0.001)
leg = cq.Workplane().rect(0.060403, 0.060403).extrude(0.75)
result = (cq.Workplane().rect(1.20302, 0.55872).extrude(0.020134).faces('<Z').fillet(0.001)
       .union(leg.val().translate((0.5*1.20302-0.5*0.060403, 0.5*0.55872-0.5*0.060403, -0.75)))
       .union(leg.val().translate((-0.5*1.20302+0.5*0.060403, 0.5*0.55872-0.5*0.060403, -0.75)))
       .union(leg.val().translate((0.5*1.20302-0.5*0.060403, -0.5*0.55872+0.5*0.060403, -0.75)))
       .union(leg.val().translate((-0.5*1.20302+0.5*0.060403, -0.5*0.55872+0.5*0.060403, -0.75))))
result.val().exportStl('CTP.stl')