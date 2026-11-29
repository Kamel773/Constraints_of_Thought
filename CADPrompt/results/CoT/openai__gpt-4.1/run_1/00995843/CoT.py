import cadquery as cq

# Parameters
d1 = 0.567213  # Diameter of base cylinder
h1 = 0.5625    # Height of base cylinder
d2 = 0.266022  # Diameter of top cylinder
h2 = 0.1875    # Height of top cylinder

# Create base cylinder
result = (
    cq.Workplane('XY')
    .circle(d1 / 2)
    .extrude(h1)
)

# Create top (tiered) cylinder on top face
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(d2 / 2)
    .extrude(h2)
)

# Export as STL
result.val().exportStl("CoT.stl")