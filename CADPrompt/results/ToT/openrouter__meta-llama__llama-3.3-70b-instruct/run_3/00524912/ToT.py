from cadquery import cq

def create_door_hinge():
    # Create the larger rectangle (door)
    door = (cq.Workplane("XY")
             .rect(0.416808, 0.033235)
             .extrude(0.75))

    # Create the smaller rectangle (hinge)
    hinge = (cq.Workplane("YZ")
              .rect(0.211685, 0.065736)
              .extrude(0.411987)
              .translate((0, 0.0065309, 0)))

    # Combine the door and hinge
    assembly = door.union(hinge)

    return assembly

# Create and export the assembly
result = create_door_hinge()
result.val().exportStl("ToT.stl")