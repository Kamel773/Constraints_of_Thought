import cadquery as cq

# 1. Sketch a circle with a diameter of 1.27949 units on the XY plane
cylinder_diameter = 1.27949
cylinder_radius = cylinder_diameter / 2

# 2. Extrude the circle sketch to create a solid cylinder
# Let's assume a standard cylinder height, e.g., 1 unit (not specified)
cylinder_height = 1.0
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# 3. Sketch a rectangle with specified length and width at the center of the top face
rect_length = 0.787604
rect_width = 0.506095

# Cut the rectangle through the whole cylinder to make it 'empty' (a slot)
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_length, rect_width)
    .cutThruAll()
)

# Export the result to STL
result.val().exportStl("MCTS.stl")