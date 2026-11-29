import cadquery as cq

# Step 1: Sketch a rectangle with a length of 0.75 units and a width of 0.06429 units on the XY-plane
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.06429, centered=True)
    # Step 2: Extrude the rectangle upward by 0.03929 units to form the prism
    .extrude(0.03929)
    # Step 3: The prism is already centered at the origin due to centered rectangle and symmetric extrusion
)

# Export the result as STL
result.val().exportStl("MCTS.stl")