from cadquery import cq

def create_tiered_rectangular_object():
    # Create a base rectangle
    base = cq.Workplane('XY').rect(1.5, 0.153061).extrude(0.918367)
    
    # Create a smaller rectangle on top of the base
    smaller_rect = (cq.Workplane('XY')
                      .rect(1.43878, 0.841837)
                      .extrude(0.229592)
                      .translate((0, 0, 0.918367)))
    
    # Combine the base and the smaller rectangle to form the tiered object
    tiered_object = base.union(smaller_rect)
    
    return tiered_object

# Save the tiered object as an STL file
result = create_tiered_rectangular_object()
result.val().exportStl("CoT_RS.stl")