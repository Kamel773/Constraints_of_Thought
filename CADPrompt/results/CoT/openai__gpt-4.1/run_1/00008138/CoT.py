import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.07812
inner_diameter = 0.046741

# Create outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_height)

# Create inner cylinder (for hollow part)
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(total_height)

# Subtract inner from outer to make it hollow
hollow_cyl = outer_cyl.cut(inner_cyl)

# Center vertically by translating along Z by half the height
hollow_cyl = hollow_cyl.translate((0, 0, total_height / 2))

# Export the STL
hollow_cyl.val().exportStl("CoT.stl")