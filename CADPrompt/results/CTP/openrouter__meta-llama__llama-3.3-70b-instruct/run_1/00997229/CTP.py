import cadquery as cq
result = (cq.Workplane()
    .rect(0.848067, 0.197368).extrude(1)
    .edges('#Z and >Y').fillet(0.157782/2)
    .faces('>Z').hole(0.094737/2)
    .faces('<Z').hole(0.094737/2))
result.val().exportStl('CTP.stl')