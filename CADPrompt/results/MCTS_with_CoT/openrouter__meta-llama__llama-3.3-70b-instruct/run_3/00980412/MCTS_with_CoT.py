import cadquery as cq
# Create a new workplane
wp = cq.Workplane('XY')
# Create a hollow right-angled triangle sketch with a base length of 0.037173 units and a height of 0.759401 units
triangle = wp.move(0, 0).line(0.037173, 0).line(0, 0.759401).close().extrude(-0.015931)
# Add a flat base plate to the triangular rack to provide stability
base_plate = wp.rect(0.1, 0.1).extrude(0.01)
# Combine the triangle and the base plate
result = triangle.union(base_plate)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")