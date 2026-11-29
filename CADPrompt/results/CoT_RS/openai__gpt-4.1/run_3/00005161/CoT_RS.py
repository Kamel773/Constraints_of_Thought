import cadquery as cq

# Dimensions
d1 = 0.38527   # Diameter of base cylinder
h1 = 0.256849  # Height of base cylinder
d2 = 0.256849  # Diameter of second cylinder
h2 = 0.493151  # Height of second cylinder

# Create the first cylinder (base)
result = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Create the second cylinder on top of the first, centered at the base
result = result.faces("<Z").workplane(centerOption="CenterOfMass").circle(d2/2).extrude(-h2)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")