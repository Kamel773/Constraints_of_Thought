from cadquery import cq

# Step 1: Sketch a circle with a radius of 0.27226 units to serve as the base of the cylinder.
result = cq.Workplane('XY').circle(0.27226).extrude(1.23718)

# Step 2 & 3: The extrude function in step 1 already creates the cylinder. 
#             To position the cylinder at the origin, we don't need any additional steps as the default is (0,0).

# Export the result to an STL file
result.val().exportStl("MCTS.stl")