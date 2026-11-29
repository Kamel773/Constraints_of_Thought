import cadquery as cq

# Base cylinder parameters
d1 = 0.567213  # diameter of base cylinder
h1 = 0.5625    # height of base cylinder

d2 = 0.266022  # diameter of top cylinder
h2 = 0.1875    # height of top cylinder

# Create base cylinder
result = (
    cq.Workplane("XY")
    .circle(d1 / 2)
    .extrude(h1)
)

# Create top tier on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(d2 / 2)
    .extrude(h2)
)

# Export the result to STL
result.val().exportStl("ToT.stl")