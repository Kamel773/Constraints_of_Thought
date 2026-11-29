from cadquery import cq

# Step 1: Sketch a hexagon with 6 sides and a side length of 1.47802 units on the X-Y plane.
hexagon = cq.Workplane("XY").polygon(6, 1.47802)

# Step 2: Extrude the hexagon sketch to a height of 0.5 units.
hexagon_extruded = hexagon.extrude(0.5)

# Step 3: Create a cylinder with a diameter of 1.2 units and a height of 0.25 units, and position it on top of the hexagon, centered and aligned with the hexagon's vertical axis.
cylinder = cq.Workplane("XY").circle(0.6).extrude(0.25)

# Step 4: Cut out the upper portion of the hexagon to make room for the cylinder, ensuring a flush top surface between the two shapes.
result = hexagon_extruded.cut(cylinder.translate((0, 0, 0.25)))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")