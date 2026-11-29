from cadquery import cq

# Step 1: Define the outer diameter and height of the cylindrical ring
outer_diameter = 1.5
height = 0.26068

# Step 2: Calculate the inner diameter of the central hole
inner_diameter = outer_diameter - 2 * 0.013033

# Step 3: Create a cylindrical ring with the specified outer and inner diameters and height
ring = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(height) - cq.Workplane("XY").circle(inner_diameter / 2).extrude(height))

# Step 4: Extrude the cylindrical ring along the y-axis
extruded_shape = ring

# Export the result as an STL file
extruded_shape.val().exportStl("Const.stl")