from cadquery import cq

# Create a new CadQuery assembly
hex_screw = cq.Workplane('XY').polygon(6, 0.61859).extrude(0.214286)

# Draw a smaller circle inside the hexagon
bolt = hex_screw.faces('>Z').workplane().circle(0.1607135).extrude(0.75025)

# Combine the hexagonal head and the bolt
screw = hex_screw.union(bolt)

# Save the output as an STL file
screw.val().exportStl('CoT_RS.stl')