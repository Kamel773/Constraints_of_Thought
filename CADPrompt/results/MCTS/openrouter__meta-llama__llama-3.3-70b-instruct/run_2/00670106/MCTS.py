from cadquery import cq

# Create a sketch of a circle with a diameter of 1.5 units in the YZ-plane
result = cq.Workplane("YZ").circle(0.75).extrude(0.440903)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")