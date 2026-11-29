from cadquery import cq

# Create a sketch of a circle with a diameter of 1.27949 units to serve as the base of the cylinder.
result = cq.Workplane('XY').circle(1.27949 / 2).extrude(1)

# Create a sketch of a rectangle with a length of 0.787604 units and a width of 0.506095 units, positioned at the center of the cylinder's base.
rect_sketch = cq.Workplane('XY').rect(0.787604 / 2, 0.506095 / 2)

# Cut out the rectangular sketch from the cylinder to create the empty rectangle in the center.
result = result.faces('YZ').workplane().center(0, 0).rect(0.787604, 0.506095).cutThruAll()

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")