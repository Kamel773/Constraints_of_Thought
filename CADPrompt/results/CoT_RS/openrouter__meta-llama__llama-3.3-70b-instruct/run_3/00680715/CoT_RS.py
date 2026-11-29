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
       .translate((0, 0, height / 2)))

# Save the ring as an STL file
ring.val().exportStl("CoT_RS.stl")