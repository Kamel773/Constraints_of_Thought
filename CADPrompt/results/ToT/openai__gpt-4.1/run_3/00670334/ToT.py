import cadquery as cq

# Parameters
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Add centered hole
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")