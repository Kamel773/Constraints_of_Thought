import cadquery as cq

# Main cylinder parameters
cylinder_diameter = 1.5
cylinder_height = 0.375

# Cutout parameters
cutout_diameter = 0.237219
cutout_height = cylinder_height + 0.01  # slightly longer to ensure through cut

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Cut the central hole
result = (
    result.faces("<Z").workplane(centerOption="CenterOfMass")
    .hole(cutout_diameter, depth=cutout_height)
)

# Export to STL
result.val().exportStl("ToT.stl")