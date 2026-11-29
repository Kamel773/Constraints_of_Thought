import cadquery as cq

cq.Workplane('XY').polygon(3, 1.19143).extrude(0.085714).faces('<Z').fillet(0.047143).vertices().hole(0.047143)
result = cq.Workplane('XY').polygon(3, 1.19143).extrude(0.085714).faces('<Z').fillet(0.047143).vertices().hole(0.047143)
result = result.faces('>Z').workplane().rect(0.1, 0.05).cutThruAll()
result = result.faces('<Z').workplane().circle(0.05).cutThruAll()
result.val().exportStl('CTP.stl')