import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.07812
inner_diameter = 0.046741
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

# Create hollow cylinder (tube)
hollow_cylinder = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .circle(inner_radius)
    .extrude(total_height)
    .translate((0, 0, total_height / 2))  # Center vertically
)

# Export as STL
hollow_cylinder.val().exportStl("CoT_RS.stl")