import cadquery as cq

# Create the base cylinder
base_diameter = 0.567213
base_radius = base_diameter / 2
base_height = 0.5625

result = (
    cq.Workplane("XY")
    .circle(base_radius)
    .extrude(base_height)
)

# Create the second (tiered) smaller cylinder on top
small_diameter = 0.266022
small_radius = small_diameter / 2
small_height = 0.1875

result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(small_radius)
    .extrude(small_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
