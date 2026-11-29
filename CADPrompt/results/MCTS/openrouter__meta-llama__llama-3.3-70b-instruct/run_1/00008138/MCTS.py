from cadquery import cq

# Create a sketch of two concentric circles
sketch = cq.Sketch("XY")
outer_circle = sketch.circle(0.07812 / 2)
inner_circle = sketch.circle(0.046741 / 2)

# Extrude the sketch of concentric circles to a height of 0.75 units
hollow_cylinder = cq.Workplane("XY").placeSketch(sketch).extrude(0.75)

# Translate the hollow cylinder along the Z-axis by half its height to center it vertically
centered_hollow_cylinder = hollow_cylinder.translate((0, 0, -0.75 / 2))

# Save the output as an STL file
centered_hollow_cylinder.val().exportStl("MCTS.stl")