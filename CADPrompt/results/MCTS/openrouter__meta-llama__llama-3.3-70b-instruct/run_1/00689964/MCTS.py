from cadquery import cq

# Step 1: Sketch a regular hexagon with a side length of 0.61859 units on the X-Y plane.
hexagon = cq.Workplane("XY").polygon(6, 0.61859)

# Step 2: Extrude the hexagonal sketch by 0.214286 units along the Z-axis to create the head of the screw.
head = hexagon.extrude(0.214286)

# Step 3: Draw a circle with a diameter of 0.321427 units inside the hexagon, centered at the same point as the hexagon.
circle = cq.Workplane("XY").circle(0.1607135)

# Step 4: Extrude the circular sketch outward by 0.75025 units along the Z-axis to create the bolt of the screw.
bolt = circle.extrude(0.75025)

# Combine the head and bolt to form the screw
screw = head.union(bolt)

# Save the output as an STL file
screw.val().exportStl("MCTS.stl")