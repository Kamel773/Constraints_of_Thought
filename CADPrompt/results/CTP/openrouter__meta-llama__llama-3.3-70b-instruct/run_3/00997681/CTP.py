import cadquery as cq
result = (cq.Workplane()
    .rect(0.058594, 0.75)
    .extrude(0.216797)
    .edges('<Z').fillet(0.005))
result.val().exportStl('CTP.stl')