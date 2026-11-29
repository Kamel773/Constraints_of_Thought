import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create main rectangle (centered at (0,0,0))
box = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate hole positions
# First hole: centered on width, near one end (let's choose 'left' end)
hole1_x = -length/2 + left_padding
hole1_y = 0

# Second and third holes: near the opposite ('right') end, symmetric about center
hole2_x = length/2 - right_padding
hole2_y =  width/2 - width_padding

hole3_x = length/2 - right_padding
hole3_y = -width/2 + width_padding

# Make holes
holes = [ (hole1_x, hole1_y), (hole2_x, hole2_y), (hole3_x, hole3_y) ]

part = box.faces('>Z').workplane().pushPoints(holes).hole(hole_dia)

# Move part up so that base is at Z=0 (centered extrude puts center at Z=0)
part = part.translate((0,0,height/2))

# Export to STL
part.val().exportStl("ToT.stl")