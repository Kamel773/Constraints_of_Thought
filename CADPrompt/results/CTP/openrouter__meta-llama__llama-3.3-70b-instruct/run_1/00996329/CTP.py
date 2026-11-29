import cadquery as cq
result = cq.Workplane().rect(0.333333, 0.083333).extrude(0.083333).union(cq.Workplane().rect(0.666667, 0.083333).translate((0, -0.083333, 0)).extrude(0.083333))
result.val().exportStl('CTP.stl')