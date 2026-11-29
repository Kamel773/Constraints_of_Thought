import cadquery as cq

# Step 1: Sketch a circle with a diameter of 1.27949 units on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(1.27949 / 2)
    .extrude(1)  # Default height; height not specified so using 1 unit
)

# Step 3: Sketch a rectangle with a length of 0.787604 units and width of 0.506095 units centered on the top face of the cylinder, then cut it through
result = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(0.787604, 0.506095, centered=True)
    .cutBlind(-1)  # Cut through the full cylinder thickness
)

# Export as STL
result.val().exportStl("MCTS.stl")