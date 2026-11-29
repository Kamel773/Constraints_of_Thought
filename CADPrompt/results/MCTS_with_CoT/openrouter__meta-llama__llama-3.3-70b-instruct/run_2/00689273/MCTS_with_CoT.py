import cadquery as cq
# Create a short, wide cylinder with a width of 0.325804 units and a diameter of 0.651607 units.
result = cq.Workplane('XY').cylinder(0.325804, 0.651607/2)
# Add a rectangular block extruding outwards from the top, center of one sector of the cylinder's curved surface,
# with a width of 0.201998 units, a height of 0.065161 units, and a length of 0.839006 units.
block = cq.Workplane('XY').rect(0.201998, 0.839006).extrude(0.065161)
# Position the rectangular block to be centered and slightly raised relative to the top surface of the cylinder
assembly = result.union(block.translate([0, 0, 0.325804 + 0.065161/2]))
# Create a hole or cavity through the cylinder and rectangular block to form the whistle's sound chamber.
hole = cq.Workplane('XY').cylinder(0.1, 0.5).translate([0, 0, -0.2])
assembly = assembly.cut(hole)
# Add a small, rounded tip to the end of the rectangular block to complete the whistle's shape.
tip = cq.Workplane('XY').sphere(0.05).translate([0, 0.839006/2, 0.325804 + 0.065161])
result = assembly.union(tip)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")