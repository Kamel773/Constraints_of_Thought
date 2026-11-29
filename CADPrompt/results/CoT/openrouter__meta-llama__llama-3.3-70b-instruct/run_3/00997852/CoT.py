from cadquery import cq

def create_tiered_rectangle():
    # Create the base rectangle
    base = (cq.Workplane("XY")
             .rect(1.5, 0.153061)
             .extrude(0.918367)
             )

    # Create the smaller rectangle on top of the base
    tier = (cq.Workplane("XY")
             .rect(1.43878, 0.841837)
             .extrude(0.229592)
             )

    # Combine the base and tier to form the tiered rectangle
    tiered_rectangle = base.union(tier)

    return tiered_rectangle

# Create and export the tiered rectangle
result = create_tiered_rectangle()
result.val().exportStl("CoT.stl")