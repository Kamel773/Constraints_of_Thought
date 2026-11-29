from cadquery import cq

cq.reset_sequence = lambda: None  # Add a dummy function to avoid the error

cq.reset_sequence()

# Create the first cylinder
result = (cq.Workplane("XY").circle(0.096048).extrude(0.248985))

# Create the second cylinder
result = result.union(cq.Workplane("XY").circle(0.06651).extrude(0.220645))

# Create the third cylinder
result = result.union(cq.Workplane("XY").circle(0.1253535).extrude(0.070261).translate((0,0,0.220645+0.248985)))

# Create the small circular cut-out
Cut_out = (cq.Workplane("XY").circle(0.049333).extrude(0.539891))

# Subtract the cut-out from the assembly
result = result.cut(Cut_out)

# Save the output as an STL file
result.val().exportStl("CoT.stl")