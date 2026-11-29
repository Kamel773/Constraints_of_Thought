from cadquery import cq

def create_object():
    # Sketch the long rectangle
    rect = (cq.Workplane("XY")
             .rect(0.647727, 0.051136)
             .extrude(0.025568)
            )
    # Sketch the small squares
    sq_len = 0.647727 / 16
    sq_height = 0.025568 / 3
    sq1 = (cq.Workplane("XY")
           .rect(sq_len, 0.051136)
           .extrude(sq_height)
           .translate((0.647727/2 - sq_len/2, 0, 0))
          )
    sq2 = (cq.Workplane("XY")
           .rect(sq_len, 0.051136)
           .extrude(sq_height)
           .translate((-(0.647727/2 - sq_len/2), 0, 0))
          )
    # Combine the rectangle and squares
    obj = rect.union(sq1).union(sq2)
    return obj

def main():
    obj = create_object()
    obj.val().exportStl("ToT.stl")

def test_create_object():
    create_object()
if __name__ == '__main__':
    main()