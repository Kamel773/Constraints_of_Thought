import cadquery as cq

# Parameters
diameter_outer = 1.5
height = 0.113636
diameter_hole = 0.738636

# Create the base cylinder
part = (
    cq.Workplane("XY")
    .circle(diameter_outer / 2)
    .extrude(height)
)

# Cut the center hole
part = (
    part.faces("<Z").workplane(centerOption='CenterOfMass')
    .hole(diameter_hole, height)
)

# Export to STL
part.val().exportStl("ToT.stl")