import cadquery as cq

# Parameters
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_offset_left = 0.228625

# Create the initial rectangle on the XY plane, centered at (0,0)
tag = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Fillet only the top left and top right corners
# Find vertical edges at the front left and front right corners at the top face
# Top left: (-length/2, width/2, height), Top right: (length/2, width/2, height)
tag = (
    tag.edges(
        cq.selectors.NearestToPointSelector((-length/2, width/2, height))
    ).fillet(fillet_radius)
    .edges(
        cq.selectors.NearestToPointSelector((length/2, width/2, height))
    ).fillet(fillet_radius)
)

# Add the circular cutout
# Cutout center: x = -length/2 + hole_offset_left, y = width/2 (top edge), z = height/2 (extrusion center)
hole_x = -length/2 + hole_offset_left
hole_y = width/2 - fillet_radius/2  # just below the fillet, but as per description, 'just below the top edges'

tag = (
    tag.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(hole_x, width/2 - 0.5*fillet_radius)
    .hole(hole_diameter)
)

# Export as STL
tag.val().exportStl("CoT.stl")
