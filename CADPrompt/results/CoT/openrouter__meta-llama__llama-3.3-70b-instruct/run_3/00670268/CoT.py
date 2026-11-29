from cadquery import cq

# Create the large cylinder
result = (cq.Workplane("XY").circle(0.235169).extrude(0.75))

# Create the second cylinder
second_cylinder = (cq.Workplane("XY").transformed(offset=(0, 0, -0.3675), rotate=(0, 0, 0)).circle(0.076271).extrude(0.082627))

# Create the third cylinder
third_cylinder = (cq.Workplane("XY").transformed(offset=(0, 0, -0.3675), rotate=(0, 0, 0)).circle(0.037991).extrude(0.190678))

# Combine the cylinders and rotate the assembly
result = (result.union(second_cylinder).union(third_cylinder))

# Rotate the assembly around the Y axis by -90 degrees
result = result.rotate((0, 0, 1), (0, 0, 0), -90)

# Save the result to an STL file
result.val().exportStl("CoT.stl")