import cadquery as cq

# Base cylinder parameters
base_diameter = 0.567213
base_height = 0.5625

# Top tier parameters
small_diameter = 0.266022
small_height = 0.1875

# Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# On the top face, add the smaller cylinder
tier = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(small_diameter / 2)
    .extrude(small_height)
)

# Export to STL
tier.val().exportStl("CoT.stl")
