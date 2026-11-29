import cadquery as cq
result = cq.Workplane().rect(0.74999, 0.73843).extrude(0.11078).fillet(0.038)
result.val().exportStl('CTP.stl')