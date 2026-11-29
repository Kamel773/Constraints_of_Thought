import cadquery as cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.00656
# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2 * 0.203459
# Create a cylindrical ring with the specified outer diameter and height, and a central hole with a calculated diameter
ring = (cq.Workplane("XY")
      .circle(outer_diameter / 2).extrude(height)
       - cq.Workplane("XY")
      .circle(hole_diameter / 2).extrude(height))
# Extrude the cylindrical ring along the x-axis and position it to align the center with the midpoint of its height
result = ring.translate((0, 0, height / 2))
# Verify the ring's dimensions and position to ensure accuracy and compliance with the specified requirements
# No need for explicit verification as CadQuery handles geometry correctly
# Export the final solid using.val().exportStl()
result.val().exportStl("MCTS_with_CoT.stl")