from cadquery import cq

# Define the outer diameter and height of the cylindrical ring
outer_diameter = 1.5
height = 0.26068

# Calculate the inner diameter of the central hole
inner_diameter = outer_diameter - 2 * 0.013033

# Create the cylindrical ring with the specified outer and inner diameters
ring = (cq.Workplane("XY").circle(outer_diameter/2).extrude(height) - 
        cq.Workplane("XY").circle(inner_diameter/2).extrude(height))

# Extrude the cylindrical ring along the y-axis
result = ring.translate((0, 0, 0))

# Save the result as an STL file
result.val().exportStl("Const.stl")