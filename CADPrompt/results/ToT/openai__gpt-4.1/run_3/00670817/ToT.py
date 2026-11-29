import cadquery as cq

# Create a sketch of a circle with diameter 1.5 units
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Create a hole with diameter 0.738636 units through the cylinder
cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636, depth=0.113636)
)

# Export the result to STL
cylinder_with_hole.val().exportStl("ToT.stl")