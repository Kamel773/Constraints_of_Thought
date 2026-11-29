import cadquery as cq

# Parameters
t_base = 0.20312
height = 0.20312
extrude_height = 0.75

# Step 1: Sketch the right triangle on the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (t_base, 0), (0, height), (0, 0)])
    .close()
)

# Step 2: Extrude the triangle
solid = triangle.extrude(extrude_height)

# Step 3: Rotate the solid by -90 degrees around the Y-axis
solid = solid.rotateAboutCenter((0, 1, 0), -90)

# Export the result
solid.val().exportStl("MCTS.stl")