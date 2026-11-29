import cadquery as cq

# Parameters
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

# The straight rectangle part (centered on origin)
rect_length = length - width  # The rectangle sits between the semi-circular ends
rect_width = width

# Start 2D profile
wp = cq.Workplane('XY')

# Draw rectangle, then add semicircular ends
profile = (
    wp.moveTo(-rect_length/2, -rect_width/2)
      .hLine(rect_length)
      .threePointArc((rect_length/2 + width/2, 0), (rect_length/2, rect_width/2))
      .hLine(-rect_length)
      .threePointArc((-rect_length/2 - width/2, 0), (-rect_length/2, -rect_width/2))
      .close()
)

# Extrude to thickness
result = profile.extrude(thickness)

# Hole positions: centers of the semicircular ends
hole_offset = (rect_length/2)  # From origin to rectangle end
hole_centers = [
    (hole_offset, 0),
    (-hole_offset, 0)
]

for (x, y) in hole_centers:
    result = result.faces('>Z').workplane().pushPoints([(x, y)]).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")