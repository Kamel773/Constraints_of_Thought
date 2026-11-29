import cadquery as cq

# Step 1: Create a circle with diameter 1.5 units on the YZ plane (workplane 'YZ')
result = (
    cq.Workplane('YZ')
    .circle(1.5 / 2)
    # Step 2: Extrude the circle along the X axis to height 0.440903 units
    .extrude(0.440903)
)

# Step 3: The orientation is correct: cylinder axis is along X.

# Export as STL
result.val().exportStl("MCTS.stl")