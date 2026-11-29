from cadquery import cq

cq = cq
# Create a large cylinder
large_cylinder = (cq.Workplane("XY").circle(0.059646 / 2).extrude(0.750036))
# Create a smaller, longer cylinder on the bottom of the first cylinder
small_cylinder = (cq.Workplane("XY").circle(0.029823 / 2).extrude(3.75018))
# Combine the two cylinders
result = large_cylinder.union(small_cylinder.translate(vec=(0,0,-0.750036)))
# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")