from cadquery import cq

# Create a new CadQuery assembly
hex_prism = cq.Workplane("XY").polygon(6, 1.5).extrude(0.016238)

# Save the output as an STL file
hex_prism.val().exportStl("CoT_RS.stl")