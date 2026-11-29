from cadquery import cq

def create_pipe():
    # Create a new CadQuery assembly
    pipe = cq.Workplane("XY").circle(0.41124).extrude(0.75)
    # Create the outer circle for the flange
    flange = cq.Workplane("XY").circle(0.4125).extrude(0.01125)
    # Subtract the inner circle from the outer circle to create the flange
    flange = flange.cut(cq.Workplane("XY").circle(0.35124).extrude(0.01125))
    # Add the flange to the pipe
    pipe = pipe.union(flange)
    return pipe

# Create the pipe and export it as an STL file
result = create_pipe()
result.val().exportStl("CoT_RS.stl")