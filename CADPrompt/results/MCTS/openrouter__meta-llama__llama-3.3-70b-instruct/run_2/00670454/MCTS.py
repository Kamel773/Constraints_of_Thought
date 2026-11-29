from cadquery import cq

# Create a sketch of a rectangle with a length of 1.125 units and a width of 1.5 units.
rect = cq.Workplane("XY").rect(1.125, 1.5)

# Extrude the sketch to a height of 0.039474 units to create the base of the rectangular object.
obj = rect.extrude(0.039474)

# Create two circular holes on the left side of the rectangle, positioned at the top and bottom, with each hole having a diameter of 0.059211 units.
cylinder1 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)
cylinder2 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)

# Position the holes at the correct inset distances from the edges of the rectangle, 0.108553 units in length and 0.098684 units in width.
cylinder1 = cylinder1.translate((0.108553, 0.098684, 0))
cylinder2 = cylinder2.translate((0.108553, -0.098684, 0))

# Subtract the holes from the rectangular object to complete the hole-puncher design.
obj = obj.cut(cylinder1)
obj = obj.cut(cylinder2)

# Save the output as an STL file.
obj.val().exportStl("MCTS.stl")