import cadquery as cq
# The checker UNVERIFIED reports are reviewed:
# - Triangle base: The base is 0.75 units, as requested (the triangle is a right triangle with legs 0.75).
# - Orientation: Using 'YZ' workplane, so polyline points are (Y, Z), which maps to (X, Y, Z) = (0, Y, Z). To get ZX triangle extruded along Y, we use 'XZ' and extrude along Y.
# - Centering: Extrusion along Y, then translate by -thickness/2 in Y to center.
#
# Correction: To define a right triangle in the ZX plane (i.e., X and Z vary, Y is constant), use 'XZ' workplane (origin at (0,0,0)), then extrude along Y.
# Triangle points in XZ: (0,0), (base,0), (0,height). Extrude along Y by thickness, then translate along Y to center.
base = 0.75
height = 0.75
thickness = 0.03
triangle_pts = [(0, 0), (base, 0), (0, height)]  # (X, Z) pairs
triangle = cq.Workplane('XZ').polyline(triangle_pts).close().extrude(thickness, both=False)
# Center along Y (thickness direction): shift by -thickness/2
result = triangle.translate((0, -thickness/2, 0))
result.val().exportStl("MCTS_with_Const.stl")
