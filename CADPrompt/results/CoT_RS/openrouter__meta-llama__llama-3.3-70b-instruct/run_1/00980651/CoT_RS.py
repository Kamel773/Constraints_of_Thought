from cadquery import cq

# Create a hexagon with 6 sides and a side length of1.47802units
hexagon = cq.Workplane("XY").polygon(6,1.47802)

# Extrude the hexagon to a height of 0.5units
hexagon = hexagon.extrude(0.5)

# Create a cylinder with a diameter of1.2 units and a height of 0.25 units
cylinder = cq.Workplane("XY").circle(0.6).extrude(0.25)

# Place the cylinder on top of the hexagon and ensure that the cylinder is extruded to half the height of the hexagon
result = hexagon.union(cylinder.translate((0, 0, 0.25)))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")