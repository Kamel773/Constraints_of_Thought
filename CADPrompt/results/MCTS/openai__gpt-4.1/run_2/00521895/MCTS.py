import cadquery as cq

# Step 1: Sketch a rectangle with a length of 1 unit and a width of 0.75 units on the XY-plane.
result = (
    cq.Workplane("XY")
    .rect(1.0, 0.75)
    # Step 2: Extrude the rectangle upward by 0.75 units to form a rectangular prism.
    .extrude(0.75)
)

# Step 3: Sketch a circle with a diameter of 0.5 units at the center of the top face of the rectangular prism.
# Create a hollow cylinder (cut a hole)
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(0.5)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")