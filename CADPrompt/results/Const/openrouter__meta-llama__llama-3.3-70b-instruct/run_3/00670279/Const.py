from cadquery import cq

# Define the outer diameter and height of the cylindrical ring
outer_diameter = 1.5
height = 0.26068

# Calculate the diameter of the central hole by reducing the outer diameter
hole_diameter = outer_diameter - 2 * 0.013033

# Create a cylindrical ring with the specified outer diameter and height
ring = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(height) - 
       cq.Workplane("XY").circle(hole_diameter / 2).extrude(height))

# Extrude the ring along the y-axis
result = ring.translate((0, 1, 0))

# Save the result as an STL file
result.val().exportStl("Const.stl")