import cadquery as cq
# Step 1: Create an extruded rectangle with a length of 1.05974 units and a width of 0.362338 units to form the upper part of the workbench.
workbench = cq.Workplane('XY').rect(1.05974, 0.362338).extrude(0.362338)
# Step 2: Cut out a smaller rectangle from the center of the extruded rectangle to make the inside hollow.
workbench = workbench.faces('<Z').rect(0.954546, 0.261039).extrude(-0.314632)
# Step 3: Add legs to the left and right side of the workbench by extruding rectangles with dimensions 0.041039 units in length and 0.136796 units in width, and a height of 0.314632 units.
leg1 = cq.Workplane('XY').rect(0.041039, 0.136796).extrude(0.314632)
leg2 = leg1.translate((0.5 * (1.05974 - 0.041039), 0, -0.362338))
leg3 = leg1.translate((-0.5 * (1.05974 - 0.041039), 0, -0.362338))
workbench = workbench.union(leg1).union(leg2).union(leg3)
# Add a rod connecting the bottom of the left and right leg.
rod = cq.Workplane('XY').circle(0.054261).extrude(0.954546)
rod = rod.translate((0, -0.136796/2, -0.676632))
workbench = workbench.union(rod)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result = workbench
result.val().exportStl("MCTS_with_CoT.stl")