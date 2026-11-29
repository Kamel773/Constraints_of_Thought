from cadquery import cq

def create_pipe():
    # Define the dimensions of the pipe
    length = 0.06  # meters
    width = 0.06   # meters
    height = 0.75  # meters
    padding = 0.0045  # meters

    # Create a workplane to build the pipe on
    s = cq.Workplane("XY").rect(length + 2*padding, width + 2*padding).extrude(height)

    # Create a hole through the center of the pipe
    hole = cq.Workplane("XY").rect(length, width).extrude(height)

    # Subtract the hole from the pipe to create the inside padding
    pipe = s.cut(hole)

    return pipe

# Create the pipe and export it to an STL file
pipe = create_pipe()
result = pipe.val().exportStl("ToT.stl")