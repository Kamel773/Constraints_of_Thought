import cadquery as cq
# Create a cylinder extruded along YZ (which is actually the X axis)
result = (cq.Workplane('YZ')
    .circle(0.375)
    .extrude(1.5, both=True)
    .faces('>X')  # Select only one face to ensure coplanarity
    .workplane(centerOption='CenterOfMass')
    .circle(0.15625)
    .cutThruAll()
)
result.val().exportStl('CTP.stl')