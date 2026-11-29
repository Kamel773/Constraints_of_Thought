from cadquery import cq

cq = cq
# Create a workplane to draw on
workplane = cq.Workplane("XY")

# Draw a regular hexagon with a side length of 0.61859 units
hexagon = workplane.polygon(6, 0.61859)

# Extrude the hexagon by 0.214286 units
hexagon_extruded = hexagon.extrude(0.214286)

# Draw a smaller circle inside the hexagon with a diameter of 0.321427 units
circle = workplane.circle(0.1607135)

# Extrude the circle outward by 0.75025 units
circle_extruded = circle.extrude(0.75025)

# Combine the extruded hexagon and circle to create the screw
screw = hexagon_extruded.union(circle_extruded)

# Save the output as an STL file
screw.val().exportStl("ToT.stl")