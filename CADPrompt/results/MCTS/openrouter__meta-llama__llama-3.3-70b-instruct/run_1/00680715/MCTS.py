from cadquery import cq

# Define the outer diameter and the height of the ring
outer_diameter = 1.5
height = 0.00656
hole_diameter = outer_diameter - 2 * 0.203459

# Sketch a circle with an outer diameter and a central hole with a calculated diameter
ring = (cq.Workplane("XY").circle(outer_diameter / 2).circle(hole_diameter / 2).extrude(height))

# Extrude the cylindrical ring along the x-axis and position it so that the center of the ring aligns with the midpoint of its height
result = ring.translate((0, 0, -height / 2))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")