from cadquery import cq

def create_model():
    # Create a rectangular prism
    rect_prism = (cq.Workplane("XY")
                   .rect(1.5, 1.2)
                   .extrude(0.15))
    
    # Create a large circular hole in the center
    large_hole = (cq.Workplane("XY")
                  .circle(0.675 / 2)
                  .extrude(0.15))
    
    # Create two smaller circular holes on the left and right sides
    small_hole1 = (cq.Workplane("XY")
                  .center(-0.675/2 - 0.033, 0)
                  .circle(0.1968 / 2)
                  .extrude(0.15))
    small_hole2 = (cq.Workplane("XY")
                  .center(0.675/2 + 0.033, 0)
                  .circle(0.1968 / 2)
                  .extrude(0.15))
    
    # Combine the rectangular prism and the holes using boolean operations
    model = (rect_prism
            .cut(large_hole)
            .cut(small_hole1)
            .cut(small_hole2))
    
    return model

# Save the model to an STL file
result = create_model().val()
result.exportStl("ToT.stl")