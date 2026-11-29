from cadquery import cq

def create_skewed_t_shape():
    # Create a sketch of a long vertical rectangle
    vertical_rect = (cq.Workplane("XY")
                     .rect(0.036, 0.0135)
                     .extrude(0.9))
    
    # Create a sketch of a smaller horizontal rectangle
    horizontal_rect = (cq.Workplane("XY")
                       .rect(0.24, 0.0135)
                       .translate((0, 0, 0.75))  # Move the rectangle closer to the top
                       .extrude(0.036))
    
    # Combine the two rectangles to create the T-shape
    t_shape = vertical_rect.union(horizontal_rect)
    
    # Export the T-shape as an STL file
    return t_shape.val().exportStl("ToT.stl")

create_skewed_t_shape()