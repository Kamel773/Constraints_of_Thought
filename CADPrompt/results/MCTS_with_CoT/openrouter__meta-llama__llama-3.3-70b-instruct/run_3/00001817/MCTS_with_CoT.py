import cadquery as cq
# Create a rectangular table top with the specified dimensions
result = (cq.Workplane('XY').rect(1.20302, 0.55872).extrude(0.020134))
# Create four legs as long extruded squares with dimensions of 0.060403 units by 0.060403 units by 0.75 units
leg = (cq.Workplane('XY').rect(0.060403, 0.060403).extrude(0.75))
# Position the legs at each corner of the table top
result = (result.faces('>Z').workplane().moveTo(-0.60101, -0.27936).move(0.060403, 0).union(leg)
             .moveTo(0.54255, -0.27936).move(0, 0).union(leg)
             .moveTo(0.54255, 0.27936).move(0, 0).union(leg)
             .moveTo(-0.60101, 0.27936).move(0, 0).union(leg))
# Combine the table top and legs into a single, unified solid body
result = result.val()
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.exportStl("MCTS_with_CoT.stl")