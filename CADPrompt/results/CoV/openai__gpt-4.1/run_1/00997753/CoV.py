import cadquery as cq

# Create the base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.655147)
    .edges().fillet(0.157235)
    .faces('>Z').workplane()
    .rect(1.44759, 1.44759)
    .extrude(-0.655147)
    .edges().fillet(0.13103)
    .translate((0, 0, 0.655147/2))
)

result.val().exportStl('CoV.stl')