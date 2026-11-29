from cadquery import cq

cq = cq
# Create a new workplane
workplane = cq.Workplane("XY")

# Draw the outer circle and perform a positive extrusion to form the cylinder
outer_cylinder = workplane.circle(1.5 / 2).extrude(0.381001)

# Draw a smaller circle within the center of the outer circle
inner_circle = workplane.circle(0.060198 / 2)

# Negatively extrude the smaller circle to create the hole through the cylinder
hole = inner_circle.extrude(-0.381001)

# Combine the outer cylinder and the hole
result = outer_cylinder.cut(hole)

# Save the result as an STL file
result.val().exportStl("ToT.stl")