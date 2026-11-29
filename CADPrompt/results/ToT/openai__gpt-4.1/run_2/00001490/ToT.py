import cadquery as cq

# Cylinder parameters
height = 0.48649
radius = 0.75

# Cutout parameters
diameter_cutout = 0.243243243243244
radius_cutout = diameter_cutout / 2

# Create main cylinder
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(height)
    # Cut central hole
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(diameter_cutout, height)
)

# Export as STL
result.val().exportStl("ToT.stl")