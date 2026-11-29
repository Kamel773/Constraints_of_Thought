import cadquery as cq
# Create a 2D sketch of the pentagon-like shape
p = cq.Workplane('XY').polyline(
    [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), 
     (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), 
     (0.725228, 0.725228), (0, 0.725228)]
).close()
# Extrude the 2D sketch to a height of 0.103604 units
result = p.extrude(0.103604)
# Translate and rotate the extruded object for proper orientation
result = result.translate((0, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")