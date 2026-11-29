import cadquery as cq
length = 0.848067
rect_width = 0.197368
circle1_diam = 0.157782
circle2_diam = 0.196626
hole_diam = 0.094737
thickness = 0.06
rect_half = length / 2
rect_width_half = rect_width / 2
circle1_rad = circle1_diam / 2
circle2_rad = circle2_diam / 2
center1 = (-rect_half, 0)
center2 = (rect_half, 0)
wp = cq.Workplane("XY")
left_circle_top = (center1[0], center1[1] + circle1_rad)
left_circle_bottom = (center1[0], center1[1] - circle1_rad)
right_circle_top = (center2[0], center2[1] + circle2_rad)
right_circle_bottom = (center2[0], center2[1] - circle2_rad)
profile = (
    wp.moveTo(*left_circle_top)
      .threePointArc((center1[0]-circle1_rad, center1[1]), left_circle_bottom)
      .lineTo(*right_circle_bottom)
      .threePointArc((center2[0]+circle2_rad, center2[1]), right_circle_top)
      .lineTo(*left_circle_top)
      .close()
)
solid = profile.extrude(thickness)
result = (
    solid.faces("<Z").workplane(centerOption="CenterOfMass")
        .pushPoints([center1, center2])
        .hole(hole_diam)
)
result.val().exportStl("MCTS_with_Const.stl")