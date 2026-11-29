import cadquery as cq

# Define dimensions (in units)
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Add a hole at the center
    .faces("+Z").workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")