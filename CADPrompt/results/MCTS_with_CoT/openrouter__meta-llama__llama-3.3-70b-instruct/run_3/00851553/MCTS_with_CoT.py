import cadquery as cq
# Create the upper part of the workbench
workbench = cq.Workplane("XY").rect(1.05974, 0.362338).extrude(0.362338)
# Cut out a smaller rectangle from the center to make the inside hollow
hollow_workbench = workbench.faces("+Z").rect(0.954546, 0.261039).extrude(-0.314632)
# Add legs to the left and right side of the workbench
leg1 = cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632)
leg2 = leg1.translate((0.5 * (1.05974 - 0.041039), 0, 0))
# Combine the workbench and the legs
workbench_with_legs = hollow_workbench.union(leg1.translate((-0.5 * (1.05974 - 0.041039), -0.5 * 0.362338 + 0.5 * 0.136796, -0.314632)))
workbench_with_legs = workbench_with_legs.union(leg2.translate((0.5 * (1.05974 - 0.041039) - 0.041039, -0.5 * 0.362338 + 0.5 * 0.136796, -0.314632)))
# Add a rod connecting the bottom of the left and right leg
rod = cq.Workplane("XY").circle(0.054261).extrude(1.05974 - 0.041039)
workbench_with_rod = workbench_with_legs.union(rod.translate((-0.5 * (1.05974 - 0.041039) + 0.5 * 0.041039 + 0.0205, -0.5 * 0.362338 + 0.5 * 0.136796 - 0.0205, -0.314632)))
# Export the final solid
result = workbench_with_rod
result.val().exportStl("MCTS_with_CoT.stl")