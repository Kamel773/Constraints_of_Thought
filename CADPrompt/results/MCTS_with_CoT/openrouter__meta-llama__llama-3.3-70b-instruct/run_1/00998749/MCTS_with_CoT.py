import cadquery as cq
# Sketch a rectangle for the base of the box with a width of 0.440093 units and a height of 0.143395 units.
base = cq.Workplane('XY').rect(0.440093, 0.143395).extrude(0.143395)
# Sketch the four walls of the box using two concentric rectangles on the top surface of the base.
wall_sketch = cq.Workplane('XY').rect(0.440093, 0.143395)
wall = wall_sketch.fillet(0.005).extrude(0.131228)
# Combine the base and wall to form the open box structure.
result = base.union(wall)
# Adjust the final position of the box by translating it to the center with coordinates (length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2).
result = result.translate((0.209573 - 0.030417, 0.0716975 - 0.030417 + 0.001564, 0.0716975))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")