import cadquery as cq

cq.Workplane().rect(1.48234, 0.413495).extrude(0.039009)
result = (cq.Workplane()
    .rect(1.48234, 0.413495)
    .extrude(0.039009)
    .faces('>Z').workplane()
    .rect(0.147465, 0.183609).cutThruAll()
    .rect(0.320737, 0.187173).cutThruAll()
)
result = result.translate((0.008832, 0, 0))
result.val().exportStl('CTP.stl')