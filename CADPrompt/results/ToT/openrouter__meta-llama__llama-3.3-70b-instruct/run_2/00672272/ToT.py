from cadquery import cq

def create_object():
    # Create a workplane
    s = cq.Workplane("XY").rect(0.647727, 0.051136).extrude(0.025568)
    
    # Calculate the dimensions of the small squares
    square_length = 0.647727 / 16
    square_width = 0.051136
    square_height = 0.025568 / 3
    
    # Create the small squares
    square1 = (cq.Workplane("XY")
                .rect(square_length, square_width)
                .extrude(square_height))
    square2 = (cq.Workplane("XY")
                .rect(square_length, square_width)
                .extrude(square_height))
    
    # Position the squares symmetrically on the center of the rectangle's shorter edges
    s = (s
        .union(square1.translate((0.647727/2 - square_length/2, 0, 0.025568 - square_height)))
        .union(square2.translate((-(0.647727/2 - square_length/2), 0, 0.025568 - square_height))))
    
    # Export to STL file
    s.val().exportStl("ToT.stl")
    
create_object()