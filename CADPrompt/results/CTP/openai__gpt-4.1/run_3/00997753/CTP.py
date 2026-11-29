import cadquery as cq

# Create the outer base rectangle, fillet, and extrude
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.655147)
    .edges('|Z').fillet(0.157235)
)

# Cut the inner filleted rectangle
cutout = (
    cq.Workplane('XY')
    .rect(1.44759, 1.44759)
    .extrude(0.655147)
    .edges('|Z').fillet(0.13103)
)

result = result.cut(cutout)

# Translate the final result
result = result.translate((0, 0, 0.655147/2))

# Export to STL
result.val().exportStl('CTP.stl')