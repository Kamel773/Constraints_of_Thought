import cadquery as cq
result = (cq.Workplane()
    .circle(0.75)
    .extrude(0.26068)
    .faces('>Z').hole(0.736984)
)
result.val().exportStl('CTP.stl')