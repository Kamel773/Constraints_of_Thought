import cadquery as cq

plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
hole_length = plate_length / 4
hole_height = plate_height / 4
hole_offset_bottom = 0.005463
translation = (-0.050509, -0.014477, 0.286873)

# Create the base plate
result = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Select only the top face ('>Z') to be co-planar
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, 0, -hole_offset_bottom - hole_height/2))
    .rect(hole_length, plate_width + 1e-3)
    .cutBlind(-hole_height)
)

# Translate the result
result = result.translate(translation)

# Export as STL
result.val().exportStl('CTP.stl')