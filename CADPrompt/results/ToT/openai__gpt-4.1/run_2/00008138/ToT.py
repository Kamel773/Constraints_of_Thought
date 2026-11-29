import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.07812
inner_diameter = 0.046741

# Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Cut the inner cylinder to make it hollow
hollow_cyl = outer_cyl.cut(
    cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)
)

# Center the cylinder vertically by translating along Z by half the height
hollow_cyl = hollow_cyl.translate((0, 0, height / 2))

# Export as STL
hollow_cyl.val().exportStl("ToT.stl")