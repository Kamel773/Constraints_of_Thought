from cadquery import cq

def create_tiered_rectangular_object():
    # Create the first rectangle
    rect1 = (cq.Workplane("XY")
              .rect(0.475652, 0.049547)
              .extrude(0.317101)
              )

    # Create the second rectangle
    rect2 = (cq.Workplane("XY")
              .rect(0.475652, 0.198188)
              .extrude(0.317101)
              )

    # Combine the two rectangles
    tiered_rect = rect1.union(rect2)

    # Export the object as an STL file
    tiered_rect.val().exportStl("ToT.stl")

# Call the function to create and export the object
create_tiered_rectangular_object()