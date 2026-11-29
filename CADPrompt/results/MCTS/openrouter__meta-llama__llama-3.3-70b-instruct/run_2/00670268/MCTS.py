from cadquery import cq

# Create a large cylinder with a height of 0.75 units and a diameter of 0.470339 units
large_cylinder = cq.Workplane('XY').circle(0.2351695).extrude(0.75)

# Create a smaller cylinder with a height of 0.082627 units and a diameter of 0.152542 units
smaller_cylinder = (
    cq.Workplane('XY')
    .circle(0.076271)
    .extrude(0.082627)
)

# Position the smaller cylinder slightly below the center of one of the circular bases of the large cylinder
smaller_cylinder = smaller_cylinder.translate((0, -0.247881, 0.75 - 0.082627 / 2))

# Create a third cylinder that is concentric with the second cylinder, with a height of 0.190678 units and a diameter of 0.075981 units
third_cylinder = (
    cq.Workplane('XY')
    .circle(0.0379905)
    .extrude(0.190678)
)

# Position the third cylinder to protrude outward from the second cylinder
third_cylinder = third_cylinder.translate((0, -0.247881, 0.75 - 0.082627 / 2 - 0.190678 / 2))

# Combine all the cylinders into a single assembly
assembly = large_cylinder.union(smaller_cylinder).union(third_cylinder)

# Rotate the entire assembly by -90 degrees around the Y-axis to orient it as desired
assembly = assembly.rotate((0, 1, 0), (0, 0, 0), -90)

# Export the assembly as an STL file
assembly.val().exportStl("MCTS.stl")