from cadquery import cq

def create_tiered_rectangular_object():
    # Create the base rectangle
    base_rect = (cq.Workplane("XY")
                  .rect(1.5, 0.153061)
                  .extrude(0.918367))

    # Create the smaller rectangle on top of the base
    smaller_rect = (cq.Workplane("XY")
                    .rect(1.43878, 0.841837)
                    .extrude(0.229592))

    # Combine the two rectangles to form the tiered object
    tiered_object = base_rect.union(smaller_rect)

    return tiered_object

# Save the output as an STL file
result = create_tiered_rectangular_object()
result.val().exportStl("CoT_RS.stl")