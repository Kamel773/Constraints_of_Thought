from cadquery import cq

def create_shape():
    # Create the original rectangular prism
    s = cq.Workplane("XY").rect(1.05964, 0.56859).extrude(0.26362)
    
    # Calculate the dimensions of the cut-out
    cut_out_length = 1.05964 / 4
    cut_out_height = 0.26362 * 3 / 4
    
    # Create the cut-out shape
    cut_out = cq.Workplane("XY").rect(cut_out_length, 0.56859).extrude(cut_out_height)
    
    # Position the cut-out on the right side of the original shape
    cut_out = cut_out.translate((1.05964 - cut_out_length, 0, 0.26362 - cut_out_height))
    
    # Cut out the smaller rectangular prism from the original shape
    s = s.cut(cut_out)
    
    return s

# Save the output as an STL file
result = create_shape()
result.val().exportStl("ToT.stl")