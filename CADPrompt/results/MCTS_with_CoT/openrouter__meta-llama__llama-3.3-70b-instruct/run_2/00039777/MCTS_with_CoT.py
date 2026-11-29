import cadquery as cq
# Create a 2D sketch of the pentagon-like shape using the provided coordinates for the vertices.
pts = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]
pts.append(pts[0]) # Close the polygon
poly = cq.Workplane('XY').polyline(pts).close()
# Extrude the 2D sketch of the pentagon-like shape to a height of 0.103604 units.
result = poly.extrude(0.103604)
# Translate and rotate the extruded pentagon-like object for proper orientation in the 3D space.
result = result.translate((0, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")