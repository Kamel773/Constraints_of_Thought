import cadquery as cq

# Dimensions (all in units as provided)
length = 1.23418
width = 0.617188
height = 0.75

cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
cyl_height = 0.140625

edge_padding = 0.118359  # distance from each end along the long axis to cylinder center

# Create the main rectangular prism (the block)
lego = cq.Workplane("XY").box(length, width, height)

# Calculate positions for the two cylinders (symmetrical along X/length, centered in Y/width)
cyl_center_y = 0  # centered along width
gap_between_cyl_centers = length - 2 * edge_padding
half_gap = gap_between_cyl_centers / 2

# Z position: cylinders are at the bottom of the block
cyl_z = -height/2 - cyl_height/2

# Add the two cylinders at the correct positions
lego = (
    lego
    .faces("<Z")  # Select bottom face
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(-half_gap, cyl_center_y), (half_gap, cyl_center_y)])
    .circle(cyl_radius)
    .extrude(-cyl_height)
)

# Export as STL
lego.val().exportStl("ToT.stl")