import cadquery as cq

# Parameters
height = 1.5
outer_dia = 0.75
inner_dia = 0.3125

# Create outer cylinder (along X axis)
outer = cq.Workplane("XZ").circle(outer_dia/2).extrude(height)

# Create inner hole (along X axis)
inner = cq.Workplane("XZ").circle(inner_dia/2).extrude(height)

# Subtract inner from outer to make hollow tube
hollow_cylinder = outer.cut(inner)

# Export as STL
hollow_cylinder.val().exportStl("CoT.stl")