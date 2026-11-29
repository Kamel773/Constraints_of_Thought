import cadquery as cq

# Create the base solid
result = (
    cq.Workplane('XY')
    .rect(0.75, 0.375)
    .extrude(0.015611)
    .faces('>Z')
    .workplane()
    .center(0.359375, 0.171875)
    .hole(0.09375, depth=None)
)

# Export the result to STL
result.val().exportStl('CTP.stl')