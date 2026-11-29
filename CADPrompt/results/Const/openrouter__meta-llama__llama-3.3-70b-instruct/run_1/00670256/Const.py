from cadquery import cq


def create_pipe():
    # Define the outer dimensions of the rectangular pipe
    length = 0.1875
    width = 0.1875
    height = 0.75
    padding = 0.014063
    
    # Calculate the inner dimensions by subtracting the padding from the outer dimensions
    inner_length = length - 2 * padding
    inner_width = width - 2 * padding
    inner_height = height
    
    # Create a rectangular solid for the outer pipe shape
    outer_shape = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Create a rectangular solid for the inner void of the pipe
    inner_shape = cq.Workplane("XY").rect(inner_length, inner_width).extrude(inner_height)
    
    # Subtract the inner shape from the outer shape to create the pipe with a hollow interior
    pipe_shape = outer_shape - inner_shape
    
    # Rotate the pipe 90 degrees around the x-axis to achieve the desired orientation
    final_pipe = pipe_shape.rotate((1, 0, 0), (0, 0, 0), 90)
    
    return final_pipe

# Create the pipe and export it as an STL file
pipe = create_pipe()
pipe.val().exportStl("Const.stl")