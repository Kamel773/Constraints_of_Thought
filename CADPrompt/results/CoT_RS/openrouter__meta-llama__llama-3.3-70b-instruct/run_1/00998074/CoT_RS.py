import cadquery as cq

# Create a new assembly
thermometer = cq.Assembly()

# Create a circle with a diameter of 0.358436 units
circle = cq.Workplane('XY').circle(0.358436 / 2).extrude(0.029536)

# Create a long thin rectangle with a length of 0.192347units, a width of 0.592709 units, and a height that is approximately 7 times its width
rectangle = cq.Workplane('XY').rect(0.192347, 0.592709).extrude(0.029536)

# Position the rectangle at the edge of the circle, overlapping by0.02193 units
combined_shape = circle.union(rectangle.translate((0, -0.358436/2 + 0.02193)))

# Create a small circular hole with a diameter of 0.052367 units, positioned 0.048552units from the edge of the rectangle
hole = cq.Workplane('XY').circle(0.052367 / 2).extrude(0.029536).translate((0, 0.592709 - 0.048552))

# Subtract the hole from the combined shape
final_shape = combined_shape.cut(hole)

# Save the output with .val().exportStl("CoT_RS.stl")
final_shape.val().exportStl("CoT_RS.stl")