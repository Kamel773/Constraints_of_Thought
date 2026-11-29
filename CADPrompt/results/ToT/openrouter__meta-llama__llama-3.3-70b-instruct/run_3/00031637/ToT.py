from cadquery import cq

def create_shape():
    # Create the original rectangular prism
    s = cq.Workplane("XY").rect(1.05964, 0.56859).extrude(0.26362)
    
    # Create the cut-out rectangular prism
    cut_out = cq.Workplane("XY").rect(0.206758, 0.56859).extrude(0.186082)
    
    # Position the cut-out on the right side of the original shape
    cut_out = cut_out.translate((1.05964 - 0.206758, 0, 0))
    
    # Cut out the smaller prism from the original shape
    s = s.cut(cut_out)
    
    return s

# Save the shape as an STL file
result = create_shape()
result.val().exportStl("ToT.stl")