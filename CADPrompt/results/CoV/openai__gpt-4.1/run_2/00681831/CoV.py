import cadquery as cq

diameter = 0.955953
width = 0.295686
trap_base = 0.163062
offset = 0.698688
trap_height = diameter - offset
circle_r = diameter / 2

# Create base cylinder
obj = cq.Workplane('XY').circle(circle_r).extrude(width)

# Position and cut out trapezium (rectangle)
obj = obj.faces('>Z').workplane(centerOption='CenterOfMass').center(0, circle_r - trap_height/2).rect(trap_base, trap_height).cutBlind(-width)

# Translate as specified
obj = obj.translate((0, width/2, -0.272116))

# Export as STL
obj.val().exportStl('CoV.stl')