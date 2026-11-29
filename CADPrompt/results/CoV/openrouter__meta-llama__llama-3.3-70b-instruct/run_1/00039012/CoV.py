import cadquery as cq

# Create the inner pipe
inner_pipe = cq.Workplane('XY').circle(0.35124).extrude(0.75)

# Create the flange
flange = cq.Workplane('XY').circle(0.4125).extrude(0.01125)

# Union the inner pipe and flange
result = inner_pipe.union(flange)

# Cut out the center of the flange
result = result.cut(cq.Workplane('XY').circle(0.35124).extrude(0.75))

# Export the result as an STL file
result.val().exportStl("CoV.stl")