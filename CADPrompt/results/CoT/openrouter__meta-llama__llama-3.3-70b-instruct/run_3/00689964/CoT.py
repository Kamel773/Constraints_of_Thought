from cadquery import cq

cq = cq
# Create a workplane to draw on
wp = cq.Workplane("XY")

# Draw a hexagon with side length 0.61859 units
hexagon = wp.polygon(6, 0.61859)

# Extrude the hexagon by 0.214286 units
hex_extrude = hexagon.extrude(0.214286)

# Draw a circle with diameter 0.321427 units
circle = wp.circle(0.1607135).extrude(0.75025)

# Combine the two shapes to create the screw
screw = hex_extrude.union(circle)

# Save the result as an STL file
screw.val().exportStl("CoT.stl")