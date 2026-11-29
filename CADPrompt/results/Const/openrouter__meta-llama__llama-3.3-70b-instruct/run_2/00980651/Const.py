from cadquery import cq

# Create a hexagon with 6 sides and a side length of 1.47802 units.
hexagon = cq.Workplane("XY").polygon(6, 1.47802)

# Extrude the hexagon to a height of 0.5 units.
hexagon = hexagon.extrude(0.5)

# Create a cylinder with a diameter of 1.2 units and a height of 0.25 units.
cylinder = cq.Workplane("XY").circle(0.6).extrude(0.25)

# Place the cylinder on top of the hexagon.
cylinder = cylinder.translate((0, 0, 0.5 - 0.25 / 2))

# Combine the hexagon and cylinder.
result = hexagon.union(cylinder)

# Export the result as an STL file.
result.val().exportStl("Const.stl")