from cadquery import cq

def create_square_frame():
    # Define the dimensions
    outer_length = 1.5
    outer_width = 1.5
    inside_padding = 0.17649
    extrusion_height = 0.00265

    # Calculate the inner dimensions
    inner_length = outer_length - 2 * inside_padding
    inner_width = outer_width - 2 * inside_padding

    # Create the square frame
    frame = (cq.Workplane("XY")
              .rect(outer_length, outer_width)
              .extrude(extrusion_height)
              .faces("<Z")
              .rect(inner_length, inner_width)
              .cutThruAll())

    return frame

# Create and export the square frame
result = create_square_frame()
result.val().exportStl("ToT.stl")