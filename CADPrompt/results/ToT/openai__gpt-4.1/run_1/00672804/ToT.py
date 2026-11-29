import cadquery as cq

# Define dimensions
length = 1.5
width = 1.5
height = 0.1125
hole_diameter = 0.15

# Create the base square and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Make the hole in the center
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")