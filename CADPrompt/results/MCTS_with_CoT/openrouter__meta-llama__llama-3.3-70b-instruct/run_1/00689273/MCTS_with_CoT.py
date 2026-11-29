import cadquery as cq
# Create a short, wide cylinder with a width of 0.325804 units and a diameter of 0.651607 units
result = (cq.Workplane("XY").circle(0.651607 / 2).extrude(0.325804))
# Create a rectangular block with specified dimensions and extrude it outwards from the top, center of one sector of the cylinder's curved surface
result = result.faces("<Z").workplane().center(0.839006 / 2, 0).rect(0.201998, 0.839006).extrude(0.065161)
# Create a smaller cylindrical hole through the center of the rectangular block and the cylinder to form the whistle's sound chamber
result = result.faces("<Z").workplane().circle(0.1).extrude(-0.325804)
# Create a tapered cylindrical protrusion at the end of the rectangular block to form the whistle's mouthpiece
result = result.faces(">X").workplane().circle(0.05).extrude(0.2, taper=10)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")