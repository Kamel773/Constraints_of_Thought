import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714

# Create the outer cylinder
town = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)
# Hollow out the inside
hollow_cylinder = town.faces('>Z').workplane().hole(inner_diameter)

# Export as STL
hollow_cylinder.val().exportStl("CoT_RS.stl")