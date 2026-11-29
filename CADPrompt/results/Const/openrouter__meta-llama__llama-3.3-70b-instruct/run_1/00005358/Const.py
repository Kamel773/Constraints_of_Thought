from cadquery import cq

# Define the parameters
outer_diameter = 1.5
height = 0.01463
inner_diameter = 1.45232

# Create a cylindrical ring with the specified outer diameter and height
ring = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)

# Add a centered cylindrical hole along the Z-axis with the specified inner diameter
hole = ring.faces('>Z').workplane().circle(inner_diameter / 2).extrude(-height, combine=False)

# Ensure the ring and hole are concentric and the hole is fully embedded within the ring
result = ring.cut(hole)

# Save the result as an STL file
result.val().exportStl("Const.stl")