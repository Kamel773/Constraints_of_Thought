import cadquery as cq

# Dimensions
d1 = 0.38527     # base diameter of first cylinder
h1 = 0.256849    # height of first cylinder
d2 = 0.256849    # diameter of second cylinder
h2 = 0.493151    # height of second cylinder

# Create first cylinder
result = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Create second cylinder on top of the first cylinder's base (centered)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").circle(d2/2).extrude(-h2)

# Export to STL
result.val().exportStl("CoT.stl")
