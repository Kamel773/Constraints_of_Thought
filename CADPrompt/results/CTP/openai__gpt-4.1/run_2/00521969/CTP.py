import cadquery as cq

# Create a rectangle, extrude it, then fillet the top and bottom vertical edges
result = (
    cq.Workplane('XY')
    .rect(0.74999, 0.73843)
    .extrude(0.11078)
    .edges('|Z')
    .fillet(0.038)
)

result.val().exportStl('CTP.stl')