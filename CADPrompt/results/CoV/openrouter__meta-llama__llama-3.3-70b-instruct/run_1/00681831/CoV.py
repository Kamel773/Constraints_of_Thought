import cadquery as cq

diameter = 0.955953
width = 0.295686
offset = 0.698688
base_length = 0.163062
trap_height = diameter - offset

result = cq.Workplane('XY').circle(diameter/2)
result = result.extrude(width)
result = result.faces('>Z').workplane().rect(base_length, trap_height, centered=True).cutThruAll()
result = result.translate((0, width/2, -0.272116))
result.val().exportStl('CoV.stl')