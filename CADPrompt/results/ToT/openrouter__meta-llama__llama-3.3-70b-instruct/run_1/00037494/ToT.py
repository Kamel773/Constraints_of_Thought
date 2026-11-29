from cadquery import cq

def create_rectangular_pipe():
    # Create a sketch of a square with dimensions 0.23077 by 0.23077 units in the X-Z plane
    s = cq.Workplane("XZ").rect(0.23077, 0.23077)
    # Extrude it 0.75 units along the Y-axis
    pipe = s.extrude(0.75)
    
    # Create a sketch of a slightly smaller square
    inside_padding = 0.023077
    smaller_square_dim = 0.23077 - 2 * inside_padding
    s2 = cq.Workplane("XZ").rect(smaller_square_dim, smaller_square_dim)
    # Extrude this smaller square negatively along the Y-axis by 0.75 units to create a hole in the original extrusion
    hole = s2.extrude(-0.75)
    
    # Subtract the hole from the pipe to create the rectangular pipe
    rectangular_pipe = pipe.cut(hole)
    
    return rectangular_pipe

# Save the output with .val().exportStl("ToT.stl")
result = create_rectangular_pipe()
result.val().exportStl("ToT.stl")