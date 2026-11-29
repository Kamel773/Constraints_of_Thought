import cadquery as cq

upright_width = 0.416667
horiz_width = 0.083333
outer_height = 1.0
outer_width = 1.0
extrude_height = 0.475
hole_diameter = 0.1375

leg_length = outer_height - horiz_width
leg_offset = (outer_width / 2) - (upright_width / 2)
horiz_y = (leg_length / 2)

# Each .rect() creates a wire, not a solid; we must .extrude() each and then combine
left_leg = cq.Workplane("XY").rect(upright_width, leg_length).translate((-leg_offset, -horiz_y, 0)).extrude(extrude_height)
right_leg = cq.Workplane("XY").rect(upright_width, leg_length).translate((leg_offset, -horiz_y, 0)).extrude(extrude_height)
horiz_bar = cq.Workplane("XY").rect(outer_width, horiz_width).translate((0, leg_length/2, 0)).extrude(extrude_height)

result = left_leg.union(right_leg).union(horiz_bar)

# Add the hole
# The horizontal bar top face is at Z=extrude_height and centered at Y=leg_length/2
# So select the face normal to +Z at (0, leg_length/2, extrude_height)
top_face = result.faces("<Z").faces("|Y").workplane(centerOption="CenterOfMass")
result = top_face.hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")