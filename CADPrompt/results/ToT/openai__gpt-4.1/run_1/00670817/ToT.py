import cadquery as cq

# Define dimensions
outer_diameter = 1.5
height = 0.113636
hole_diameter = 0.738636

# Create outer cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Cut the central hole
result = (
    cylinder
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, height)
)

# Export as STL
result.val().exportStl("ToT.stl")