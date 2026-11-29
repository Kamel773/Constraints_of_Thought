from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.06, 0.06).extrude(0.75)

# Create the inner rectangle with the given padding
inner_rect = cq.Workplane("XY").rect(0.06 - 2* 0.0045, 0.06- 2 * 0.0045).extrude(0.75)

# Subtract the inner rectangle from the outer rectangle to create the pipe
pipe = result - inner_rect

# Save the result as an STL file
pipe.val().exportStl("CoT_RS.stl")