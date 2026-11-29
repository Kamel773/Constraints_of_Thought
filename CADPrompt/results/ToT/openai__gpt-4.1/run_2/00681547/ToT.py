import cadquery as cq

# Rectangle dimensions
rect_length = 0.043025   # x (width)
rect_height = 0.985934   # y (height)
extrude_height = 1.39258 # z (thickness)

# Cut parameters
top_edge_length = rect_height - 1.19693  # Remaining length of the top edge after cuts
cut_width = (rect_length - 0.563939) / 2 # Horizontal distance from each side to start the cut

def hex_tile():
    # Define the six points of the irregular hexagon, starting from bottom left, counterclockwise
    pts = [
        (0, 0),  # Bottom left
        (rect_length, 0),  # Bottom right
        (rect_length, rect_height - cut_width),  # Right vertical edge up to start of cut
        (rect_length - cut_width, rect_height),  # Top right after cut
        (cut_width, rect_height),  # Top left after cut
        (0, rect_height - cut_width)  # Left vertical edge up to start of cut
    ]
    return (
        cq.Workplane("XY")
        .polyline(pts).close()
        .extrude(extrude_height)
    )

result = hex_tile()

# Export as STL
result.val().exportStl("ToT.stl")