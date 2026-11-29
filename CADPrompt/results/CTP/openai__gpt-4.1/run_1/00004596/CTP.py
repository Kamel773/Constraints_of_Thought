import cadquery as cq

# Create a 0.375 diameter circle on the XY plane and extrude it 1.5 units in both directions (default along Z)
result = (
    cq.Workplane('XY')
    .circle(0.375)
    .extrude(1.5, both=True)  # Removed dir argument; extrude along default Z axis
    .faces('>Z')        # Select only the top (+Z) face, which is planar
    .workplane(centerOption='CenterOfMass')
    .circle(0.15625)
    .cutThruAll()
)

# Export the result to an STL file
result.val().exportStl('CTP.stl')