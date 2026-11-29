import cadquery as cq

# Create a rectangular base and extrude it
result = (
    cq.Workplane('XY')
    .rect(0.74999, 0.73843)
    .extrude(0.11078)
    .edges('|Z')
    .fillet(0.038)  # Fillet vertical edges
)

# Export the result as STL
result.val().exportStl('CoV.stl')