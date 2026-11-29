import cadquery as cq

diameter = 0.955953
width = 0.295686
offset = 0.698688
trap_height = diameter - offset
trap_base = 0.163062
result = cq.Workplane('XY').circle(diameter/2)
result = result.extrude(trap_height)
result = result.faces('XY').workplane().rect(trap_base, trap_height, centered=[1, 0])
result = result.cut(result.faces('top').workplane().rect(trap_base, trap_height, centered=[1, 0]))
result = result.cutBlind(-width)
result = result.translate((0, width/2,-0.272116))
result.val().exportStl('CoV.stl')