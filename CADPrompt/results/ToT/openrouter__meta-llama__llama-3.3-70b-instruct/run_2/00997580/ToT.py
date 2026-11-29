from cadquery import cq

def create_object():
    # Create a sketch of the larger rectangle
    result = (cq.Workplane("XY")
              .rect(1.125, 1.5)
              .extrude(0.06)
               )

    # Create a sketch of the smaller rectangle on the top face
    # and negatively extrude it to form the slot
    result = (result.faces(">Z")
              .workplane()
              .center(0.5625, 0.75)
              .rect(0.3825, 0.7575)
              .cutThruAll()
               )

    return result

# Save the output as an STL file
result = create_object()
result.val().exportStl("ToT.stl")