import cadquery as cq

d = 0.75
h = 0.75
t = 0.375
r = 0.133929
result = (cq.Workplane('XY').rect(d, d).extrude(-h).edges('>Z').fillet(t).faces('>Z').wires().toPending().extrude(0.16071).cut(cq.Workplane('XY').circle(r).extrude(0.16071)))
result.val().exportStl('CTP.stl')