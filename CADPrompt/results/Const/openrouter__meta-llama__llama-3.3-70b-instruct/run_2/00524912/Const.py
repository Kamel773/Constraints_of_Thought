from cadquery import cq

def create_door_hinge():
    # Create the larger rectangle for the door
    larger_rectangle = (cq.Workplane("XY")
                        .rect(0.416808, 0.033235)
                        .extrude(0.75)
                        .translate((0, 0, 0.375)))

    # Create the smaller rectangle for the hinge
    smaller_rectangle = (cq.Workplane("XY")
                         .rect(0.211685, 0.065736)
                         .extrude(0.411987)
                         .rotate((0, 0, 1), (0, 0, 0), 90)
                         .translate((0, 0.0065309, 0.2059935 - 0.411987/2 + 0.0065309)))

    # Combine the larger and smaller rectangles to form the final object
    result = larger_rectangle.union(smaller_rectangle)

    return result

result = create_door_hinge()
result.val().exportStl("Const.stl")