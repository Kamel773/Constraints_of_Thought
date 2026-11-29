from cadquery import cq

# Create a sketch of an isosceles trapezium with a base length of 0.3 units, a top length of 0.225 units, and a height of 0.1875 units, centered at the origin.
ttrapezium_sketch = cq.Sketch("XY")
ttrapezium_sketch.segment((-0.15, -0.09375), (0.15, -0.09375))  # base
ttrapezium_sketch.segment((0.15, -0.09375), (0.1125, 0.09375))  # right side
ttrapezium_sketch.segment((0.1125, 0.09375), (-0.1125, 0.09375))  # top
ttrapezium_sketch.segment((-0.1125, 0.09375), (-0.15, -0.09375))  # left side
ttrapezium_sketch.close()

# To fix the error, we should first build the shape from the sketch, then extrude it.
ttrapezoidal_prism = ttrapezium_sketch.val().extrude(0.75)

ttrapezoidal_prism.val().exportStl("MCTS.stl")