from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.06, 0.06).extrude(0.75)

# Create the inner shape with padding
inner_shape = cq.Workplane("XY").rect(0.06 - 2 * 0.0045, 0.06 - 2 * 0.0045).extrude(0.75)

# Subtract the inner shape from the outer shape to create the pipe
result = result.cut(inner_shape)

# Save the result to an STL file
result.val().exportStl("CoT.stl")