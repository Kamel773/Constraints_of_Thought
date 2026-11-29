import cadquery as cq; import numpy as np
# Create a new workplane
workplane = cq.Workplane('XY')
# Define the points for the spline curve
points = [(0, 0), (0.024896, 0), (0.024896, 0.752339)]
# Create a spline curve through the points
spline = workplane.spline(points)
# Add a straight line to the end of the spline curve
straight_line = spline.lineTo(0.024896, 0.752339 + 0.1)
# Combine the spline curve and straight line into a single wire
wire = spline.combine(straight_line)
# Extrude the wire to a depth of 0.018672 units
result = wire.extrude(0.018672)
# Add fillets to the corners of the L-shaped object
result = result.fillet(0.001)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")