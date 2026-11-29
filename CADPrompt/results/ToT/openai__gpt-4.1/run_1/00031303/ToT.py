import cadquery as cq

# Parameters
rect_length = 0.75  # along Y
rect_width = 0.75   # along X
extrude_height = 0.16071
semicircle_diameter = 0.75
semicircle_radius = semicircle_diameter / 2
cutout_diameter = semicircle_diameter / 4  # 0.1875
cutout_diameter = 0.267857  # override as per prompt
cutout_radius = cutout_diameter / 2

# Start a workplane
result = (
    cq.Workplane("XY")
    # Draw rectangle (top left corner is at (-rect_width/2, 0.0), bottom right at (rect_width/2, rect_length) )
    .rect(rect_width, rect_length)
    # Move to bottom center and add semicircle at bottom
    .moveTo(0, -rect_length/2)
    .radiusArc((semicircle_radius, -rect_length/2), semicircle_radius)
    .radiusArc((0, -rect_length/2), semicircle_radius)
    .close()
    .extrude(extrude_height)
)

# Make the cutout at the center of the semicircle (bottom center)
result = (
    result.faces("<Z").workplane(centerOption='CenterOfBoundBox')
    .center(0, -rect_length/2)
    .hole(cutout_diameter, depth=extrude_height)
)

# Export as STL
result.val().exportStl("ToT.stl")