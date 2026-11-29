import cadquery as cq
# Step 1: Sketch a circle with a diameter of 0.358436 units
circle = cq.Workplane('XY').circle(0.358436 / 2).extrude(0.029536)

# Step 2: Sketch a long thin rectangle with a length of 0.192347 units, a width of 0.592709 units, and a height that is approximately 7 times its width at the edge of the circle, overlapping by 0.02193 units.
rectangle = cq.Workplane('XY').rect(0.192347, 0.592709).extrude(0.592709 * 7)

# Combine the circle and rectangle
thermometer_body = circle.union(rectangle)

# Step 3: Create a small circular hole with a diameter of 0.052367 units near the top edge of the rectangle, positioned 0.048552 units from the edge.
hole = cq.Workplane('XY').circle(0.052367 / 2).extrude(0.029536)

# Position the hole
positioned_hole = hole.translate((0, 0.592709 - 0.048552, 0))

# Subtract the hole from the thermometer body
final_thermometer = thermometer_body.cut(positioned_hole)

# Export the final solid as an STL file
final_thermometer.val().exportStl("MCTS_with_CoT.stl")