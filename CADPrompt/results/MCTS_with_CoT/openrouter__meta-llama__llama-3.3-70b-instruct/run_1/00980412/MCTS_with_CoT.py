import cadquery as cq
# Create a new workplane
workplane = cq.Workplane('XY')

# Create a hollow right-angled triangle sketch with a base length of 0.037173 units and a height of 0.759401 units
triangle = workplane.moveTo(0, 0).lineTo(0.037173, 0).lineTo(0, 0.759401).close()

# Extrude the hollow right-angled triangle sketch to a thickness of 0.015931 units to form the 3D triangular rack object
rack = triangle.extrude(0.015931)

# Add a fillet to the edges of the 3D triangular rack object to smooth out the corners
rack = rack.fillet(0.001)

# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
rack.val().exportStl("MCTS_with_CoT.stl")