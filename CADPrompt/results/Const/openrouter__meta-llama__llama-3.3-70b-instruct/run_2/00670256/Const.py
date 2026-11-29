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
    
    # Create a rectangular prism for the outer pipe
    outer_prism = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Create a rectangular prism for the inner void
    inner_prism = cq.Workplane("XY").rect(inner_length, inner_width).extrude(inner_height)
    
    # Subtract the inner prism from the outer prism to create the pipe with a thinner wall
    pipe = outer_prism - inner_prism
    
    # Rotate the pipe 90 degrees around the x-axis
    rotated_pipe = pipe.rotate(cq.Vector(1, 0, 0), angleDegrees=90, axisEndPoint=cq.Vector(1, 0, 0))
    
    return rotated_pipe

# Save the output as an STL file
result = create_pipe().val()
result.exportStl("Const.stl")