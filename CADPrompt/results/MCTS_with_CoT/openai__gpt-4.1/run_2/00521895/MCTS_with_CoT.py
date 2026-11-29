import cadquery as cq
# Step 1: Create a rectangle sketch with length 1 unit and width 0.75 units on the XY plane
base = cq.Workplane('XY').rect(1, 0.75)
# Step 2: Extrude the rectangle sketch to a height of 0.75 units
prism = base.extrude(0.75)
# Step 3: Create a circle sketch with a diameter of 0.5 units at the center of the top face of the rectangular prism
hollow_cylinder = (prism.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(0.25)
    .cutBlind(-0.75))
hollow_cylinder.val().exportStl("MCTS_with_CoT.stl")