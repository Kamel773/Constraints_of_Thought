import cadquery as cq

# Create a rectangle and extrude it
result = (
    cq.Workplane('XY')
    .rect(0.74999, 0.73843)
    .extrude(0.11078)
    .edges('|Z')
    .fillet(0.038)
    .edges('#Z')
    .fillet(0.038)
)

# Export the result to STL
result.val().exportStl('CTP.stl')