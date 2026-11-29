import cadquery as cq
# Create the workbench surface
workbench = cq.Workplane("XY").rect(1.05974, 0.362338).extrude(0.362338)
# Cut out the hollow interior
hollow_workbench = workbench.faces("+Z").rect(0.954546, 0.261039).extrude(-0.314632)
# Create the legs
leg = cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632)
# Add the legs to the workbench
workbench_with_legs = hollow_workbench.union(leg.translate((0.5 * (1.05974 - 0.041039), 0.5 * (0.362338 - 0.136796), -0.314632)))
workbench_with_legs = workbench_with_legs.union(leg.translate((-0.5 * (1.05974 - 0.041039), 0.5 * (0.362338 - 0.136796), -0.314632)))
# Create the rod
rod = cq.Workplane("XY").circle(0.054261).extrude(1.05974 - 0.041039)
# Add the rod to the workbench
final_workbench = workbench_with_legs.union(rod.translate((0, -0.5 * (0.362338 + 0.136796), -0.314632 + 0.041039)))
# Export the final solid
final_workbench.val().exportStl("MCTS_with_CoT.stl")