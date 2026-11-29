import cadquery as cq

# Step 1: Sketch a rectangle with a length of 1 unit and a width of 0.75 units on the XY plane.
length = 1.0
width = 0.75
height = 0.75
cylinder_diameter = 0.5

# Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Sketch a circle with a diameter of 0.5 units at the center of the top face of the rectangular prism, then cut a cylinder to make it hollow
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cylinder_diameter / 2)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("MCTS.stl")