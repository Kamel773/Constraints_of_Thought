import cadquery as cq
# Create a large cylinder with a height of 0.75 units and a diameter of 0.470339 units
large_cylinder = cq.Workplane('XY').circle(0.470339 / 2).extrude(0.75)
# Create a smaller cylinder with a height of 0.082627 units and a diameter of 0.152542 units
smaller_cylinder = cq.Workplane('XY').circle(0.152542 / 2).extrude(0.082627)
# Position the smaller cylinder slightly below the center of one of the circular bases of the large cylinder
assembly = large_cylinder.union(smaller_cylinder.translate([0, 0, -0.75 / 2 - 0.082627 / 2 + 0.247881]))
# Create a third cylinder that is concentric with the second cylinder and protrudes outward
third_cylinder = cq.Workplane('XY').circle(0.075981 / 2).extrude(0.190678)
# Position the third cylinder
assembly = assembly.union(third_cylinder.translate([0, 0, -0.75 / 2 - 0.082627 / 2 + 0.247881]))
# Rotate the entire assembly by -90 degrees around the Y-axis
result = assembly.rotate((0, 1, 0), (0, 0, 0), -90)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")