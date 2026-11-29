import cadquery as cq

# Parameters
height = 0.75
outer_diam = 0.07812
inner_diam = 0.046741

# Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diam / 2)
    .circle(inner_diam / 2)
    .extrude(height)
    .translate((0, 0, height / 2))
)

# Export as STL
result.val().exportStl("ToT.stl")