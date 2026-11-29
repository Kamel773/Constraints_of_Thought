import cadquery as cq
# Step 1: Sketch a rectangle with a length of 1.5 units and a width of approximately 1.37143 units.
result = cq.Workplane('XY').rect(1.5, 1.37143)
# Step 2: Extrude the sketched rectangle to a height of 0.078171 units to form the rectangular plate.
result = result.extrude(0.078171)
# Step 3: Sketch a smaller rectangle with a length of 0.085714 units and a height of 0.078171 units on the center of the front profile of the plate, positioned 0.685714 units from the left edge.
groove = cq.Workplane('XY').rect(0.085714, 0.078171).translate((0.685714 - 0.042857, 0))
# Subtractively extrude the smaller rectangle through the centerline of the larger rectangle to create a slotted groove.
result = result.cut(groove.extrude(0.078171))
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")