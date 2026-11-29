from cadquery import cq

def create_tiered_rectangular_object():
    # Create the base rectangle
    base = (cq.Workplane("XY")
             .rect(1.5, 0.153061)
             .extrude(0.918367)
             )

    # Create the smaller rectangle on top of the base
    smaller_rect = (cq.Workplane("XY")
                    .rect(1.43878, 0.841837)
                    .extrude(0.229592)
                    )

    # Combine the base and smaller rectangle to form the tiered object
    tiered_object = base.union(smaller_rect.translate((0, 0, 0.918367)))

    return tiered_object

# Create the tiered rectangular object and export it to STL
result = create_tiered_rectangular_object()
result.val().exportStl("CoT_RS.stl")