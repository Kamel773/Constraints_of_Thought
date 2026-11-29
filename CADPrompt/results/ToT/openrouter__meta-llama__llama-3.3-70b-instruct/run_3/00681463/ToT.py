from cadquery import cq

def create_rectangular_object():
    # Define the dimensions of the rectangular object
    length = 1.5
    width = 0.004152
    height = 0.720946
    fillet_radius = 0.077855
    
    # Create a workplane to build the object on
    rect = (cq.Workplane("XY")
             # Draw the rectangular shape
          .rect(length, width)
             # Extrude the shape to the specified height
          .extrude(height)
             # Fillet the edges along the length
          .edges(">|Z|Y")
          .fillet(fillet_radius))
    
    return rect

# Create and export the rectangular object
result = create_rectangular_object().val()
result.exportStl("ToT.stl")