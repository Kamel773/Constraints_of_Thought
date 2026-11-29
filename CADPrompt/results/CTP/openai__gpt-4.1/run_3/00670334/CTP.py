import cadquery as cq
# Create a rectangle and extrude it
result = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(0.75, 0.4)
    .extrude(0.2375)
    # Select only the top face (which is co-planar)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(0.11875)
)
# Export the result as STL
result.val().exportStl('CTP.stl')