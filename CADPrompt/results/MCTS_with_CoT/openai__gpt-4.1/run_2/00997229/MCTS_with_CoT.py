import cadquery as cq
rect_length = 0.848067
rect_width = 0.197368
thickness = 0.04
circle1_diam = 0.157782
circle2_diam = 0.196626
hole_diam = 0.094737
rect_half_len = rect_length / 2
rect_half_wid = rect_width / 2
circle1_center = (-rect_half_len, 0)
circle2_center = (rect_half_len, 0)
wp = cq.Workplane('XY')
# Create the main rectangle as a solid
profile = wp.rect(rect_length, rect_width).extrude(thickness / 2, both=True)
# Create first circle as a solid
circle1 = cq.Workplane('XY').center(circle1_center[0], circle1_center[1]).circle(circle1_diam / 2).extrude(thickness / 2, both=True)
# Create second circle as a solid
circle2 = cq.Workplane('XY').center(circle2_center[0], circle2_center[1]).circle(circle2_diam / 2).extrude(thickness / 2, both=True)
# Union the shapes
wrench_3d = profile.union(circle1).union(circle2)
# Add holes through the two circles
wrench_3d = wrench_3d.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([
    (circle1_center[0], circle1_center[1]),
    (circle2_center[0], circle2_center[1])
]).hole(hole_diam)
wrench_3d.val().exportStl("MCTS_with_CoT.stl")