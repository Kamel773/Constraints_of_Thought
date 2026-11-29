import cadquery as cq
length = 1.5
width = 0.016304
height = 1.22283
hole_dia = 0.130435
hole_spacing = 0.195652
hole_count = 3
hole_x = 0.433378
# The box is centered at (0,0,0):
# X runs from -length/2 to +length/2
# Y runs from -width/2 to +width/2
# Z runs from -height/2 to +height/2
# Holes should be along Z (height), centered in width (Y=0), at X=hole_x from left edge (X=-length/2 + hole_x)
hole_x_pos = -length/2 + hole_x
hole_y_pos = 0
# Place the first hole at the topmost position, then step down by hole_spacing
holes_z = [height/2 - (hole_dia/2) - i*hole_spacing for i in range(hole_count)]
result = cq.Workplane('XY').box(length, width, height)
result = result.faces('>Y').workplane(centerOption='CenterOfMass').pushPoints([(hole_x_pos, zc) for zc in holes_z]).hole(hole_dia, depth=width)
result.val().exportStl("MCTS_with_Const.stl")
