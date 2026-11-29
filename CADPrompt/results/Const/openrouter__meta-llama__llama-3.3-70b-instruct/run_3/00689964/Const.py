from cadquery import cq

# Create a sketch of a regular hexagon for the screw head
hexagon = cq.Workplane("XY").polygon(6, 0.61859)

# Extrude the hexagon sketch to create the screw head
screw_head = hexagon.extrude(0.214286)

# Draw a smaller circle inside the hexagon for the bolt
bolt = cq.Workplane("XY").circle(0.1607135).extrude(0.75025)

# Combine the screw head and bolt
screw = screw_head.union(bolt)

# Export the screw as an STL file
screw.val().exportStl("Const.stl")