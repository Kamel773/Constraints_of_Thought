from cadquery import cq

# Step 1: Create a hexagonal base with 6 sides and a side length of 1.47802 units.
hexagon = cq.Workplane("XY").polygon(6, 1.47802)

# Step 2: Extrude the hexagonal base to a height of 0.5 units.
hexagon = hexagon.extrude(0.5)

# Step 3: Create a cylindrical shape with a diameter of 1.2 units.
cylinder = cq.Workplane("XY").circle(1.2 / 2).extrude(0.25)

# Step 4: Place the cylindrical shape on top of the hexagonal base, ensuring alignment and correct positioning.
result = hexagon.union(cylinder.translate((0, 0, 0.5 - 0.25 / 2)))

# Export the result as an STL file
result.val().exportStl("Const.stl")