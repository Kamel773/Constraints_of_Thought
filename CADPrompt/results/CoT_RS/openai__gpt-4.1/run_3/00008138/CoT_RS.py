import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.07812
inner_diameter = 0.046741
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

# Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_radius).extrude(total_height)

# Create the inner (cut) cylinder
inner_cyl = cq.Workplane("XY").circle(inner_radius).extrude(total_height)

# Subtract the inner cylinder from the outer cylinder to make it hollow
hollow_cyl = outer_cyl.cut(inner_cyl)

# Center the cylinder vertically by translating it along Z by half its height
hollow_cyl = hollow_cyl.translate((0, 0, total_height / 2))

# Export as STL
hollow_cyl.val().exportStl("CoT_RS.stl")
