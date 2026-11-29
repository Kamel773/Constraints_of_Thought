import cadquery as cq

# Step 1: Create a box with the specified dimensions, centered at the origin
length = 0.61135  # meters
width = 0.36026   # meters
height = 0.33843  # meters

result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Step 2: Verify centering (centered=(True, True, True) ensures origin centering)
# Step 3: Double-check dimensions (parameters set above)

# Step 4: Assign solid to 'result' variable and export as STL
result.val().exportStl("MCTS_with_CoT.stl")