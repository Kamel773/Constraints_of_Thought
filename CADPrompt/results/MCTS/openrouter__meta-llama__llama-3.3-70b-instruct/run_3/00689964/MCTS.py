from cadquery import cq

# Step 1: Sketch a regular hexagon with a side length of 0.61859 units on the X-Y plane.
hexagon_sketch = cq.Workplane("XY").polygon(6, 0.61859)

# Step 2: Extrude the hexagon sketch by 0.214286 units to create the head of the screw.
hexagon_extrude = hexagon_sketch.extrude(0.214286)

# Step 3: Draw a circle with a diameter of 0.321427 units inside the hexagon, centered at the same point as the hexagon.
circle_sketch = cq.Workplane("XY").circle(0.1607135)

# Extrude the circle sketch by 0.75025 units to create the bolt of the screw.
bolt_extrude = circle_sketch.extrude(0.75025 + 0.214286)

# Combine the hexagon and bolt to create the screw.
screw = hexagon_extrude.union(bolt_extrude)

# Save the output as an STL file.
screw.val().exportStl("MCTS.stl")