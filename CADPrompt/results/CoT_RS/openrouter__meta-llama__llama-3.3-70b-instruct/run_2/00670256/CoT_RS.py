from cadquery import cq

def create_pipe():
    # Define the length, width, and height of the pipe
    length = 0.1875
    width = 0.1875
    height = 0.75
    padding = 0.014063
    
    # Create the outer rectangle
    outer_rect = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Create the inner rectangle with padding
    inner_rect = cq.Workplane("XY").rect(length - 2 * padding, width - 2 * padding).extrude(height)
    
    # Subtract the inner rectangle from the outer rectangle to create the pipe
    pipe = outer_rect - inner_rect
    
    # Rotate the pipe 90 degrees around the x-axis
    pipe = pipe.rotate((1, 0, 0), (0, 0, 0), 90)
    
    return pipe

# Create the pipe and export it to an STL file
result = create_pipe()
result.val().exportStl("CoT_RS.stl")