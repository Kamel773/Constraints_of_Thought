import cadquery as cq

w_col = 0.416667
w_base = 0.083333
h_col = 0.475
depth = 0.083333
gap_between_legs = 0.75
total_width = w_col * 2 + gap_between_legs

# Draw the outer rectangle for the full U outline
u = cq.Workplane('XY').rect(total_width, h_col).extrude(depth)

# Cut out the inner rectangle between the legs, leaving columns at left and right
inner_x = gap_between_legs
inner_y = h_col - w_base
# The cut should be performed from the top face with a new workplane
u = u.faces('>Z').workplane(centerOption='CenterOfMass').center(0, w_base/2).rect(inner_x, inner_y).cutBlind(-depth)

# Drill the hole in the center of the horizontal part (tabletop of inverted table)
u = u.faces('>Y').workplane(centerOption='CenterOfBoundBox').center(0, 0).circle(0.1375/2).cutThruAll()

# Export to STL
cq.exporters.export(u, 'CoV.stl')