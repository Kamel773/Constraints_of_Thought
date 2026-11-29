from cadquery import cq

def create_object():
    # Create a long rectangle
    rect = (cq.Workplane("XY")
             .rect(0.647727, 0.051136)
             .extrude(0.025568)
             )

    # Create two small squares
    square_length = 0.647727 / 16
    square_width = 0.051136
    square_height = 0.025568 / 3
    square1 = (cq.Workplane("XY")
               .rect(square_width, square_length)
               .extrude(square_height)
               .translate([(0.647727 - square_length) / 2, 0, 0])
               )
    square2 = (cq.Workplane("XY")
               .rect(square_width, square_length)
               .extrude(square_height)
               .translate([-(0.647727 - square_length) / 2, 0, 0])
               )

    # Combine the rectangle and squares
    obj = rect.union(square1).union(square2)
    return obj

obj = create_object()
result = obj.val().exportStl("CoT.stl")