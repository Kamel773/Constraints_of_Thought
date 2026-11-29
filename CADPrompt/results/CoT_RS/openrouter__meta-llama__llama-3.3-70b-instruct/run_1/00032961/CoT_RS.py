from cadquery import cq

# Create a new CadQuery assembly
result = None

# Create a sketch of the rectangle with semi-circular ends
rect = cq.Workplane("XY").rect(1.49973,0.16071)

# Add semi-circular ends to the rectangle
semi_circular_ends = rect.fillet(0.080357/2)

# Extrude the shape
extruded_shape = semi_circular_ends.extrude(0.05357)

# Create two holes near the center of each semi-circular end
holes = extruded_shape.faces("+Z").fillet(0.0401785).holes(0.080357/2)

# Save the result as an STL file
result = holes.val()
result.exportStl("CoT_RS.stl")