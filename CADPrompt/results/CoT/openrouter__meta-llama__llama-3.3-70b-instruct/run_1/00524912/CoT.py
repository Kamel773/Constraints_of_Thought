from cadquery import cq

def create_door_hinge():
    # Create the larger rectangle
    door = (cq.Workplane("XY")
             .rect(0.416808, 0.033235)
             .extrude(0.75))

    # Create the smaller rectangle
    hinge = (cq.Workplane("YZ")
              .rect(0.211685, 0.065736)
              .extrude(0.411987)
              .translate((0, 0.033235 / 2 + 0.065736 / 2 + 0.0065309, 0)))

    # Combine the two rectangles
    assembly = door.union(hinge)

    return assembly

# Create and export the STL file
result = create_door_hinge()
result.val().exportStl("CoT.stl")