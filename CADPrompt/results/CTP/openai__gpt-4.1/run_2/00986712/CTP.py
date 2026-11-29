import cadquery as cq

length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.07  # Reduced to avoid overlapping/invalid fillet
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_offset = 0.2  # Changed to be positive, within the face

# Create the rectangular base
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    # Fillet all vertical edges (after extrusion, on vertical edges)
    .edges('|Z')
    .fillet(fillet_radius)
    # Select the bottom face
    .faces('>Z')  # Use top face for through holes
    .workplane()
    .pushPoints([
        (hole_offset, hole_offset),
        (length - hole_offset, hole_offset - width)
    ])
    .hole(hole_diameter)
)

result.val().exportStl('CTP.stl')