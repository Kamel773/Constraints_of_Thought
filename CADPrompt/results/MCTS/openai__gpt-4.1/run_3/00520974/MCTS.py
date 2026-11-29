import cadquery as cq

# Step 1: Sketch a square with each side measuring 0.25 units on the XY plane
result = (
    cq.Workplane("XY")
    .rect(0.25, 0.25)
    .extrude(0.5)  # Step 2: Extrude the square to a height of 0.5 units
)

# Step 3 is implicitly satisfied: base is on XY by default

# Step 4: Export the final solid as an STL file
result.val().exportStl("MCTS.stl")