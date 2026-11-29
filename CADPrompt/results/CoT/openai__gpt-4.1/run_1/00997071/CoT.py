import cadquery as cq

# Dimensions
g_length = 0.636792  # Main rectangle length (X)
g_width = 0.56638   # Main rectangle width  (Y)
extrude_height = 0.099057

side_rect_length = g_length + 0.113207*2  # 0.863206
side_rect_width = 0.141509

hole_diameter = 0.318396

# Start a 2D sketch
result = (
    cq.Workplane("XY")
    # Main rectangle, centered at origin
    .rect(g_length, g_width)
    # Top side rectangle (centered at +Y edge)
    .rect(side_rect_length, side_rect_width).translate((0, (g_width/2 + side_rect_width/2)))
    # Bottom side rectangle (centered at -Y edge)
    .rect(side_rect_length, side_rect_width).translate((0, -(g_width/2 + side_rect_width/2)))
    # Union all as a single wire
    .combine()
    # Extrude to thickness
    .extrude(extrude_height)
    # Cut central circular hole
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
