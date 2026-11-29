import cadquery as cq

# Step 1: Sketch and extrude the rectangular block
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Create the base block
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Cut the centered hole from the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("MCTS.stl")