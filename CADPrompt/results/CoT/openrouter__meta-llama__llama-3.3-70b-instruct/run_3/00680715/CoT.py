from cadquery import cq

# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.00656

# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2 * 0.203459

# Create a cylindrical ring with a central hole
ring = (cq.Workplane("XY")
       .circle(outer_diameter / 2)
       .circle(hole_diameter / 2)
       .extrude(height)
       )

# Position the ring so that its center aligns with the midpoint of its height
ring = ring.translate((0, 0, -height / 2))

# Extrude the ring along the x-axis
ring = ring.translate((0, 0, 0))

# Save the output as an STL file
ring.val().exportStl("CoT.stl")