import cadquery as cq

# Parameters
rect_length = 0.75  # Along Y
rect_width = 0.75   # Along X
semicircle_diam = 0.75
semicircle_radius = semicircle_diam / 2
extrude_height = 0.16071
cutout_diam = semicircle_diam / 4
cutout_radius = cutout_diam / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Sketch rectangle (centered at origin)
    .rect(rect_width, rect_length)
    # Add semi-circle to the bottom edge (centered at bottom of rectangle)
    .workplane(offset=0)
    .center(0, -rect_length/2)
    .radiusArc((semicircle_radius, 0), semicircle_radius)
    .radiusArc((-semicircle_radius, 0), semicircle_radius)
    .close()
    # Extrude the U-shaped sketch
    .extrude(extrude_height)
)

# Cutout location: center of semi-circle = (0, -rect_length/2, extrude_height/2)
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')  # Corrected centerOption
    .transformed(offset=(0, -rect_length/2, 0))
    .hole(cutout_diam, depth=extrude_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")