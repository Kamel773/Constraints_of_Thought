from cadquery import cq

def create_tiered_rectangle():
    # Create the base rectangle
    base_rect = (cq.Workplane("XY")
                  .rect(1.5, 0.153061)
                  .extrude(0.918367))

    # Create the smaller rectangle on top of the base
    small_rect = (cq.Workplane("XY")
                  .rect(1.43878, 0.841837)
                  .extrude(0.229592))

    # Combine the two rectangles to form the tiered appearance
    tiered_rect = base_rect.union(small_rect)

    # Export the result as an STL file
    tiered_rect.val().exportStl("ToT.stl")

create_tiered_rectangle()