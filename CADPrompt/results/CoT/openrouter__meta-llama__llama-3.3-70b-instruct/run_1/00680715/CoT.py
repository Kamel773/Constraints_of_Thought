from cadquery import cq

cq = cq
# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.00656
# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2 * 0.203459
# Create a cylinder for the outer shape of the ring
ring = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
# Create a cylinder for the central hole
hole = cq.Workplane('XY').circle(hole_diameter / 2).extrude(height)
# Subtract the central hole from the outer shape to create the ring
ring = ring.cut(hole)
# The extrude method does not support offset parameter, it seems like you are trying to move the object, use translate instead
ring = ring.translate((1,0,0))
# Position the ring so that its center aligns with the midpoint of its height
ring = ring.translate((0,0,-height/2))
# Save the ring as an STL file
ring.val().exportStl("CoT.stl")