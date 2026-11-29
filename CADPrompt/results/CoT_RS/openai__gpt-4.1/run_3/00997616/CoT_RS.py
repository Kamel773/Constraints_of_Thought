import cadquery as cq

# Parameters
rect_width = 1.30586
rect_height = 0.616516
tri_height = 1.25576 - rect_height  # Height of top triangle
corner_cut_base = 0.019678
corner_cut_height = 0.101205
extrude_height = 0.023051

# Create the base rectangle and triangle as a 2D sketch for extrusion
workplane = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .polyline([
        (rect_width/2, rect_height/2),
        (0, rect_height/2 + tri_height),
        (-rect_width/2, rect_height/2),
    ])
    .close()
    # Cut bottom-left corner
    .polyline([
        (-rect_width/2, -rect_height/2),
        (-rect_width/2 + corner_cut_base, -rect_height/2),
        (-rect_width/2, -rect_height/2 + corner_cut_height)
    ])
    .close()
    # Cut bottom-right corner
    .polyline([
        (rect_width/2, -rect_height/2),
        (rect_width/2 - corner_cut_base, -rect_height/2),
        (rect_width/2, -rect_height/2 + corner_cut_height)
    ])
    .close()
)

# Extrude the sketch
plate = workplane.extrude(extrude_height)

# Rotate -90 deg around Z axis
plate = plate.rotate((0,0,0), (0,0,1), -90)

# Translate to center at (0.605354, -0.75, 0)
plate = plate.translate((0.605354, -0.75, 0))

# Export as STL
plate.val().exportStl("CoT_RS.stl")
