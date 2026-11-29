from cadquery import cq

def create_pipe():
    # Define the dimensions
    length = 0.06  # meters
    width = 0.06   # meters
    height = 0.75  # meters
    padding = 0.0045  # meters

    # Create a rectangle with the given dimensions
    rect = cq.Workplane("XY").rect(length, width)

    # Extrude the rectangle to create the pipe
    pipe = rect.extrude(height)

    # Create a smaller rectangle for the inside of the pipe
    inner_rect = cq.Workplane("XY").rect(length - 2 * padding, width - 2 * padding)

    # Extrude the smaller rectangle to create the inside of the pipe
    inner_pipe = inner_rect.extrude(height)

    # Subtract the inside of the pipe from the outside to create the hollow pipe
    result = pipe.cut(inner_pipe)

    return result

# Create the pipe and export it to an STL file
result = create_pipe()
result.val().exportStl("ToT.stl")