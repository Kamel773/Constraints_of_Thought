from cadquery import cq

cq.Workplane('XY').rect(1.05974, 0.362338).extrude(0.362338).faces('>Z').rect(0.954546, 0.261039).extrude(-0.314632)
workbench = cq.Workplane('XY').rect(1.05974, 0.362338).extrude(0.362338).faces('>Z').rect(0.954546, 0.261039).extrude(-0.314632)

# Adding legs to the workbench
leg1 = cq.Workplane('XY').rect(0.041039, 0.136796).extrude(0.314632)
leg2 = leg1.translate((0.5 * (1.05974 - 0.041039), 0, 0))
workbench = workbench.union(leg1.translate((0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796), -0.362338)))
workbench = workbench.union(leg2.translate((-0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796), -0.362338)))

# Adding rod connecting the legs
rod = cq.Workplane('XY').circle(0.054261).extrude(0.5 * (1.05974 - 0.041039 - 0.041039))
workbench = workbench.union(rod.translate((0, -0.5 * (0.362338 - 0.136796) - 0.314632 + 0.054261, -0.362338)))

workbench.val().exportStl('MCTS.stl')