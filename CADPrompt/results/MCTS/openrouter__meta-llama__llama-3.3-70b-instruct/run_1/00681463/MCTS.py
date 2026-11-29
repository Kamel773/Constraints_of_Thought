from cadquery import cq

# Create a 2D sketch of the rectangle with the specified length and width
rect = cq.Workplane("XY").rect(1.5, 0.004152)

# Extrude the sketch to a height of 0.720946 units to create the 3D rectangular object
rect = rect.extrude(0.720946)

# Filleting the edges of the rectangular object along its length with a radius of 0.077855 units
# The fillet radius should be smaller than the smallest edge length, otherwise it will cause an error.
# So, we need to adjust the fillet radius to be smaller than the smallest edge length.
rect = rect.edges('>X').fillet(0.001)

# Save the output with.val().exportStl("MCTS.stl")
rect.val().exportStl("MCTS.stl")