import cadquery as cq

# Parameters
height = 1.5  # length of the cylinder
outer_diameter = 0.75
inner_diameter = 0.3125

# Create the outer cylinder (horizontal orientation: along X axis)
outer_cyl = cq.Workplane("YZ").circle(outer_diameter / 2).extrude(height)

# Create the inner hole
inner_cyl = cq.Workplane("YZ").circle(inner_diameter / 2).extrude(height)

# Subtract the inner hole from the outer cylinder
hollow_cyl = outer_cyl.cut(inner_cyl)

# Export to STL
hollow_cyl.val().exportStl("ToT.stl")