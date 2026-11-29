import cadquery as cq
# Step 1: Create a rectangle with length 1 unit and width 0.75 units as the base sketch.
wp = cq.Workplane('XY').rect(1, 0.75)
# Step 2: Extrude the rectangle to a height of 0.75 units.
prism = wp.extrude(0.75)
# Step 3: Create a circle with a diameter of 0.5 units centered on the top face of the prism.
hollow_cyl = prism.faces('>Z').workplane().circle(0.25).cutThruAll()
hollow_cyl.val().exportStl("MCTS_with_CoT.stl")