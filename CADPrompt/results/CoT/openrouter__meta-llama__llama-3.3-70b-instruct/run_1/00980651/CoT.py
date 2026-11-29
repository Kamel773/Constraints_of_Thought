from cadquery import cq

# Create a hexagon with 6 sides and a side length of 1.47802 units
hexagon = cq.Workplane("XY").polygon(6, 1.47802)

# Extrude the hexagon to a height of 0.5 units
hexagon = hexagon.extrude(0.5)

# Create a cylinder with a diameter of 1.2 units and a height of 0.25 units
# The cylinder should be extruded to half the height of the hexagon, which is 0.25 units
# So, we don't need to adjust the height of the cylinder
radius = 1.2 / 2
height = 0.25
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Place the cylinder on top of the hexagon
# To do this, we need to position the cylinder at the center of the hexagon
# Since the hexagon is created at the origin, we can simply add the cylinder to the hexagon
result = hexagon.union(cylinder)

# Save the result as an STL file
result.val().exportStl("CoT.stl")