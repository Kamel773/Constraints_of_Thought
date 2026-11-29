import cadquery as cq

# Step 1: Define the base rectangle dimensions
length = 0.043025  # This is the 'height' of the tile (Y dimension)
width = 0.985934   # This is the 'width' of the tile (X dimension)

# Step 2: Tile height is the rectangle's length
tile_height = length

# Step 3: Calculate the top edge length after corner cuts
top_edge_length = tile_height - 1.19693

# Step 4: Calculate the offset distance to cut from each top corner
cut_offset = (width - 0.563939) / 2

# Step 5: Define the polygon vertices for the irregular hexagon
# The base is at y=0, and the top is at y=tile_height
# The cuts are on the top two corners, so the top edge is shorter and inset by 'cut_offset' from each side
polygon_vertices = [
    (0, 0),                             # Lower left corner
    (width, 0),                        # Lower right corner
    (width, tile_height - cut_offset),  # Right vertical up to start of cut
    (width - cut_offset, tile_height),  # Top right cut-in
    (cut_offset, tile_height),          # Top left cut-in
    (0, tile_height - cut_offset)       # Left vertical up to start of cut
]

# Step 6: Extrude the profile to form the 3D tile
extrude_height = 1.39258

result = (
    cq.Workplane("XY")
    .polyline(polygon_vertices)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("Const.stl")