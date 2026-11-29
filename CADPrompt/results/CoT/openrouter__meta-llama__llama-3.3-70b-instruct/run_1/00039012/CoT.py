from cadquery import cq

# Create the outer cylinder for the pipe
outer_cylinder = cq.Workplane("XY").circle(0.4125).extrude(0.75)

# Create the inner cylinder for the hollow part of the pipe
inner_cylinder = cq.Workplane("XY").circle(0.35124).extrude(0.75)

# Create the flange at the base of the pipe
flange = cq.Workplane("XY").circle(0.4125).extrude(0.01125)

# Combine the outer cylinder and the flange
pipe_with_flange = outer_cylinder.union(flange)

# Subtract the inner cylinder from the pipe to create the hollow part
hollow_pipe = pipe_with_flange.cut(inner_cylinder)

# Save the result to an STL file
hollow_pipe.val().exportStl("CoT.stl")