import cadquery as cq
result = cq.Workplane('XY').rect(1.05974, 0.362338).extrude(0.362338).faces('>Z').rect(0.954546, 0.261039).extrude(-0.314632)
leg = cq.Workplane('XY').rect(0.041039, 0.136796).extrude(0.314632)
result = result.faces('<Z').workplane().moveTo(-0.5 * (1.05974 - 2 * 0.041039), -0.5 * 0.362338 + 0.5 * 0.136796).union(leg).moveTo(0.5 * (1.05974 - 2 * 0.041039), -0.5 * 0.362338 + 0.5 * 0.136796).union(leg)
rod = cq.Workplane('XY').circle(0.054261).extrude(1.05974 - 2 * 0.041039)
result = result.faces('<Z').workplane().moveTo(-0.5 * (1.05974 - 2 * 0.041039), -0.5 * 0.362338 + 0.5 * 0.136796).union(rod)
result.val().exportStl('CTP.stl')