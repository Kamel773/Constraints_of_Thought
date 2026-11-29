import cadquery as cq
# Step 1: Create a rectangle sketch with length 1 unit and width 0.75 units on the XY plane
result = cq.Workplane('XY').rect(1, 0.75)
# Step 2: Extrude the rectangle sketch to a height of 0.75 units
result = result.extrude(0.75)
# Step 3: Create a circle with a diameter of 0.5 units centered on the top face of the rectangular prism
result = result.faces('>Z').workplane().circle(0.25).cutThruAll()
result.val().exportStl("MCTS_with_CoT.stl")