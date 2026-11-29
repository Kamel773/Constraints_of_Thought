import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.07812
inner_diameter = 0.046741

# Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_height)

# Create the inner cylinder for hollowing
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(total_height)

# Subtract the inner from the outer to make it hollow
hollow_cyl = outer_cyl.cut(inner_cyl)

# Center vertically by translating along Z by half its height
hollow_cyl = hollow_cyl.translate((0, 0, total_height / 2))

# Export to STL
hollow_cyl.val().exportStl("CoT_RS.stl")