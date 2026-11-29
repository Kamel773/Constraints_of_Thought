import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.07812
inner_diameter = 0.046741

# Create the outer cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(total_height)
    .translate((0, 0, total_height / 2))
)

# Export as STL
result.val().exportStl("CoT.stl")