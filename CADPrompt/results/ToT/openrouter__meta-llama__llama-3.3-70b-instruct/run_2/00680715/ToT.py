from cadquery import cq

cq = cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.00656
# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2 * 0.203459
# Create the ring
ring = (cq.Workplane("XY")
       .circle(outer_diameter / 2)
       .extrude(height)
       .faces(">Z")
       .circle(hole_diameter / 2)
       .cutThruAll())
# Extrude the ring along the x-axis and position it
result = ring.translate((0,0, height / 2))
# Save the result as an STL file
result.val().exportStl("ToT.stl")