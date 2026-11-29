import cadquery as cq

diameter = 0.955953
width = 0.295686
trap_base = 0.163062
trap_height = diameter - 0.698688

result = cq.Workplane('XY').circle(diameter/2).extrude(width)
result = result.faces('>Z').workplane().rect(trap_base, trap_height, centered=[1, 0])
result = result.cutThruAll()
result = result.translate((0, 0, -0.272116))

result.val().exportStl('CoV.stl')