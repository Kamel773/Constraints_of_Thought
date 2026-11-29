import cadquery as cq
# Step 1: Sketch a circle with a diameter of 0.567213 units on the XY plane
result = cq.Workplane('XY').circle(0.567213 / 2)
# Step 2: Extrude the sketched circle by 0.5625 units to create the main cylinder
result = result.extrude(0.5625)
# Step 3: On the top face of the main cylinder, sketch a circle with a diameter of 0.266022 units centered at the same point
result = result.faces('>Z').workplane().circle(0.266022 / 2).extrude(0.1875)
# Export the final solid
result.val().exportStl('MCTS_with_CoT.stl')