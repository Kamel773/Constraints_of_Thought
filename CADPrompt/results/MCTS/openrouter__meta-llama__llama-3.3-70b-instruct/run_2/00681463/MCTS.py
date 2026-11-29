from cadquery import cq

# Create a base sketch of a rectangle with a length of1.5 units and a width of 0.004152 units.
result = cq.Workplane("XY").rect(1.5, 0.004152)

# Extrude the base sketch to a height of 0.720946 units to create the rectangular object.
result = result.extrude(0.720946)

# Filleting the edges along the length of the rectangular object with a radius of approximately 0.077855 units.
# The issue arises from the small width of the rectangle, which is not suitable for filleting with the given radius.
# We will reduce the fillet radius to a smaller value to avoid the error.
result = result.fillet(0.001)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")