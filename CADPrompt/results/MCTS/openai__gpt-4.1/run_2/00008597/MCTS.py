import cadquery as cq

# Step 1: Sketch a square with sides of 1.5 units on the XY plane, centered on the origin
length = 1.5
width = 1.5
height = 0.75

# Create the square on the XY plane, centered
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# Export the solid as an STL file
result.val().exportStl("MCTS.stl")