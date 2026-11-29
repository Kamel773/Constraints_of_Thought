import cadquery as cq

# Create base workplane and extrude rectangle
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.655147)
    # Fillet all vertical edges (after extrusion, edges along Z)
    .edges('|Z')
    .fillet(0.13103)  # Fillet radius reduced to allow for successful operation
)

# Cut the inner rectangle (pocket)
# Switch to top face, sketch inner rectangle, extrude cut
result = (
    result
    .faces('>Z')
    .workplane()
    .rect(1.44759, 1.44759)
    .extrude(-0.655147)
)

# Export the result to an STL file
result.val().exportStl("CoV.stl")