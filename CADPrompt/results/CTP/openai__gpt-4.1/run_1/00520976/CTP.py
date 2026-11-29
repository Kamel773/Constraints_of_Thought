import cadquery as cq

# Create the base
result = (
    cq.Workplane('XY')
    .rect(0.75, 0.75)
    .extrude(0.25)
    .faces('>Z')
    .workplane()
    .rect(0.15, 0.15)  # Removed the invalid 'center' argument
    .transformed(offset=(0.6, 0.6, 0))
    .cutBlind(-0.5)
)

# Export to STL
result.val().exportStl('CTP.stl')