from cadquery import cq

# Create a sketch of a regular hexagon for the screw head
hexagon = cq.Workplane("XY").polygon(6, 0.61859)

# Extrude the hexagon to form the head of the screw
hexagon_extrusion = hexagon.extrude(0.214286)

# Draw a circle inside the hexagon for the screw bolt
circle = cq.Workplane("XY").circle(0.1607135).extrude(0.75025)

# Combine the hexagon and circle extrusions to form the screw
screw = hexagon_extrusion.union(circle)

# Export the screw as an STL file
screw.val().exportStl("Const.stl")