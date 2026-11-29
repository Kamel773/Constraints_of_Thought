from cadquery import cq

# Create a large cylinder
large_cylinder = (cq.Workplane("XY").circle(0.059646 / 2).extrude(0.750036))

# Create a smaller, longer cylinder
smaller_cylinder = (cq.Workplane("XY").circle(0.059646 / 4).extrude(3.75018))

# Combine the two cylinders
result = large_cylinder.union(smaller_cylinder.translate(vec=(0, 0, -0.750036)))

# Save the result to an STL file
result.val().exportStl("CoT.stl")