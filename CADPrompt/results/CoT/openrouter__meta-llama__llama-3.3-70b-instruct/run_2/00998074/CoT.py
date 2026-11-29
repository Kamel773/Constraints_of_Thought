from cadquery import cq

# Sketch a circle with a diameter of 0.358436units
_circle = cq.Workplane('XY').circle(0.358436 / 2).extrude(0.1)

# Sketch a long thin rectangle with a length of 0.192347units, a width of 0.592709 units, and a height that is approximately 7 times its width
_rectangle = cq.Workplane('XY').rect(0.192347, 0.592709).extrude(0.1)

# Position the rectangle so that the bottom of the rectangle touches the circle but isn't fully merged, overlapping by0.02193 units
combined = _circle.union(_rectangle.translate((0, -0.358436/2 + 0.02193)))

# Create a small circular hole with a diameter of 0.052367 units, positioned 0.048552units from the edge of the rectangle
_hole = cq.Workplane('XY').circle(0.052367/ 2).translate((0, 0.592709 - 0.048552)).extrude(0.1)

# Subtract the hole from the combined shape
result = combined.cut(_hole)

# The issue arises from trying to extrude the result again. Instead, we should save the result directly.
thermometer = result

# Save the output with .val().exportStl("CoT.stl")
thermometer.val().exportStl("CoT.stl")