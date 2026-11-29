import cadquery as cq

# Tag dimensions
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746

# Hole dimensions and position
dia = 0.195965
offset_from_left = 0.228625
hole_center_y = width/2  # Centered vertically
hole_center_x = -length/2 + offset_from_left  # Since workplane is centered on (0,0)
hole_center = (hole_center_x, hole_center_y - width/2 + fillet_radius + dia/2)  # Just below the fillet

# Create the base rectangle
tag = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Fillet top edges (we'll select the top two edges by their position)
tag = tag.edges('|Z and (>Y or <Y)').fillet(fillet_radius)

# Cutout hole: position is offset from left and just below fillet
hole_y = width/2 - fillet_radius - dia/2  # Just below the fillet
hole_x = -length/2 + offset_from_left

# Cut the hole
out = tag.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(hole_x, hole_y)]).hole(dia)

# Export
out.val().exportStl("ToT.stl")