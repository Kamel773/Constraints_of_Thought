from cadquery import cq

# Create a workplane
workplane = cq.Workplane("XY").center(0, 0)

# Draw a regular hexagon with a side length of 0.61859 units
hexagon = workplane.polygon(6, 0.61859)

# Extrude the hexagon by 0.214286 units
hexagon_extruded = hexagon.extrude(0.214286)

# Draw a smaller circle inside the hexagon with a diameter of 0.321427 units
circle = workplane.circle(0.1607135)

# Extrude the circle outward by 0.75025 units to resemble the bolt of a screw
circle_extruded = circle.extrude(0.75025)

# Combine the extruded hexagon and circle to create the screw object
screw = hexagon_extruded.union(circle_extruded)

# Save the output with .val().exportStl("CoT.stl")
screw.val().exportStl("CoT.stl")