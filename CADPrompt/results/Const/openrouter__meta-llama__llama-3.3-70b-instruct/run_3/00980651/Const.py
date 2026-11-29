from cadquery import cq

# Create a hexagon with 6 sides and a side length of1.47802 units.
hexagon = cq.Workplane("XY").polygon(6,1.47802)

# Extrude the hexagon to a height of0.5 units.
hexagon_extruded = hexagon.extrude(0.5)

# Create a cylinder with a diameter of1.2 units and a height of 0.25 units.
cylinder = cq.Workplane("XY").circle(0.6).extrude(0.25)

# Place the cylinder on top of the hexagon.
compound = hexagon_extruded.union(cylinder.translate((0, 0, 0.5 - 0.25/2)))

# Save the compound object as an STL file.
compound.val().exportStl("Const.stl")