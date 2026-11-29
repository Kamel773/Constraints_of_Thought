import cadquery as cq

# Create a box with filleted corners
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.655147)
    .edges('|Z').fillet(0.157235)  # Only vertical (extruded) edges can be filleted here
    .faces('>Z')
    .workplane()
    .rect(1.44759, 1.44759)
    .cutBlind(-0.655147)
    .edges('|Z').fillet(0.13103)  # Again, only fillet the vertical edges
)

# Export the result to STL
result.val().exportStl('CTP.stl')