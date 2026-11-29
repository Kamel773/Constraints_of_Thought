from cadquery import cq

# Create a new CadQuery assembly
ring = cq.Workplane("XY").circle(0.75).extrude(0.01463)

# Create the inner hole
inner_hole = cq.Workplane("XY").circle(0.72616).extrude(0.01463)

# Subtract the inner hole from the outer ring
result = ring - inner_hole

# Save the result to an STL file
result.val().exportStl("CoT.stl")