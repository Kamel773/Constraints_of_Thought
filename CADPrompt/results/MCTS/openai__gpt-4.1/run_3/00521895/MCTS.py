import cadquery as cq

# Step 1: Sketch a rectangle with a length of 1 unit and a width of 0.75 units on the XY plane.
length = 1.0
width = 0.75
height = 0.75
cyl_diameter = 0.5
cyl_radius = cyl_diameter / 2

# Create the rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2 and 3: Create a hollow cylinder (through hole) at the center of the rectangle
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(cyl_diameter, height)
)

# Export as STL
result.val().exportStl("MCTS.stl")